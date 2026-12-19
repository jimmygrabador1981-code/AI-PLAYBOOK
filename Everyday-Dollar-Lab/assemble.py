#!/usr/bin/env python3
"""Join two authorized local exports. No network access or credentials required."""
import argparse
import json
import pathlib
import subprocess

def probe(path):
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format",
        "-of", "json", str(path)
    ], text=True))

def main():
    p = argparse.ArgumentParser()
    p.add_argument("first", type=pathlib.Path)
    p.add_argument("second", type=pathlib.Path)
    p.add_argument("output", type=pathlib.Path)
    p.add_argument("--width", type=int, default=1920)
    p.add_argument("--height", type=int, default=1080)
    args = p.parse_args()
    if args.width % 2 or args.height % 2 or args.width < 2 or args.height < 2:
        p.error("Dimensions must be positive even numbers")
    for f in (args.first, args.second):
        if not f.is_file():
            p.error(f"Missing input: {f}")
        streams = {s["codec_type"] for s in probe(f)["streams"]}
        if not {"audio", "video"} <= streams:
            p.error(f"Input needs video and audio: {f}")
    if args.output.exists() or args.output.resolve() in (args.first.resolve(), args.second.resolve()):
        p.error("Output must be a new file")
    w, h = args.width, args.height
    video = f"scale={w}:{h}:force_original_aspect_ratio=decrease:force_divisible_by=2,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p,setpts=PTS-STARTPTS"
    audio = "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,asetpts=PTS-STARTPTS"
    filters = f"[0:v]{video}[v0];[1:v]{video}[v1];[0:a]{audio}[a0];[1:a]{audio}[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]"
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-n",
        "-i", str(args.first), "-i", str(args.second),
        "-filter_complex", filters, "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        str(args.output)
    ], check=True)
    result = probe(args.output)
    print(json.dumps({"output": str(args.output), "duration": result["format"]["duration"],
                      "streams": [{k: s.get(k) for k in ("codec_type","codec_name","width","height")} for s in result["streams"]]}, indent=2))

if __name__ == "__main__":
    main()
