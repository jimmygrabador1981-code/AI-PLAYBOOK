# Everyday Dollar Lab assembly

The reusable GitHub Actions workflow `everyday-dollar-lab-assemble.yml` joins two authorized MP4s into a 1920×1080 H.264/AAC file. It preserves aspect ratio and checks for audio and video streams. The output is an Actions artifact retained for 14 days.

## Input contract

An upstream, authorized producer must upload an Actions artifact named `edl-export-parts`, with `part1.mp4` and `part2.mp4` at its root. The producer and assembly workflow must run in the same repository. The assembler accepts the producer's run ID. A producer can call the reusable workflow automatically after uploading its artifact.

```yaml
jobs:
  # produce is your authorized media-producing job
  assemble:
    needs: produce
    uses: ./.github/workflows/everyday-dollar-lab-assemble.yml
    with:
      source_run_id: ${{ github.run_id }}
      artifact_name: edl-export-parts
    permissions:
      actions: read
      contents: read
```

The workflow also supports manual dispatch for an existing producer run. Download the `edl-episode-final` artifact to review the result. For local use, run `python3 Everyday-Dollar-Lab/assemble.py part1.mp4 part2.mp4 final.mp4` with FFmpeg and ffprobe installed.

## Current integration boundary

Videosly can look up connected VideoExpress clips and compose them with narration through its supported connector. The current session's browser could not access direct Videosly export URLs. No supported connector transfer from those existing exports into GitHub Actions was verified. The assembly workflow does not retrieve those blocked URLs, and no producer is configured here. Connect an authorized producer that can deliver the files to the artifact before expecting end-to-end automation.

The script was smoke-tested with two synthetic audiovisual clips. Actual episode exports, visual quality, captions, audio transitions and runtime still need verification. The script does not lengthen a short episode or add VideoExpress animation. Review the final result before publishing.
