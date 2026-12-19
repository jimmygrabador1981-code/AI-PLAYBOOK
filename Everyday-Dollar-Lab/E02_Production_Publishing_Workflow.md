# Everyday Dollar Lab — Production and publishing workflow

## Format and editorial standards

- Personal finance for a broad US audience. Use practical, original examples, clear explanations, and an educational/entertainment disclaimer stating this is not financial advice.
- Landscape 16:9. Target 9–10 minutes of substantive narration. Measure the actual voice track before committing to a runtime. Do not add silent padding to meet the target.
- Keep Mr. Ledger consistent as a silver-haired 2D cartoon presenter with navy glasses, navy blazer and teal tie. White background, restrained navy/teal accents, readable captions.
- Start with a relatable hook, explain the problem, show a worked example, discuss trade-offs, give an actionable check and end with a CTA. Verify claims and calculations against primary sources. Keep source dates and limitations in the script.

## Production

1. Research the topic, write and review the narration and storyboard. Keep scene IDs, narration, source notes and planned time ranges together.
2. In Videosly, build approved Part 1 and Part 2 separately with consistent character, professional US English narration, captions and quiet background music (Episode 02 used 6%). Export both. Confirm the two scripts form one continuous story.
3. Export the matching stills. In VideoExpress use Image to Video with the original still as the first frame, 2D style, fixed camera, specific small hand/object motion, no speech or audio. Avoid new objects, changed faces and camera-only movement. Check the actual rendered motion and identity before accepting a clip.
4. Match each clip to its exact source scene and narration. Exclude unrelated images and clips from other episodes. Keep original narration and music continuous. Remove generated clip audio. Preserve or rebuild accurate captions and ensure they do not overlap important graphics.
5. Assemble in order at 16:9. If a matching animation is unavailable, retain the original scene and record the gap. Prefer additional genuine image-to-video renders when a scene needs motion. Inspect the join, caption timing, black frames, text legibility, motion artifacts, loudness and duration. Review the entire export before publishing.

## Local assembly option

Use FFmpeg to normalize the parts to the same resolution, frame rate and codec. Insert only reviewed matching clips at mapped time ranges, retaining original audio. If source captions are burned in, preserve them or reconstruct them from the approved transcript with accurate timing. Check the output with ffprobe and a full decode. Use a separate subtitle track when practical.

Episode 02 used a selective cutaway approach: 13 short VideoExpress clips were placed in relevant sections, while other scenes retain the Videosly visuals. Some cutaways are conceptually related rather than exact source-image matches. This is not full character animation throughout. The original source audio ran about 7:22, below the 10-minute target. The final export is 720p. Future episodes should plan sufficient narration and verify exact source-to-clip matching before assembly.

## Publish

1. Confirm the destination is the Everyday Dollar Lab YouTube channel.
2. Upload the single final MP4 in YouTube Studio when Videosly cannot post the external assembly. Do not publish the two source parts separately.
3. Add a clear title, description, disclaimer, relevant keywords and a custom thumbnail if available. Set the audience accurately, review checks and disclosures, and select Public when authorized.
4. Verify the visibility in Studio after processing. A submitted upload can remain pending until SD processing completes. Record the video URL and avoid duplicate uploads.

## Episode 02 record

- Title: Buy Now, Pay Later: Four Small Payments, One Payday Problem
- Video: https://youtu.be/9bhmvHfs6eE
- Public release was submitted in Studio. SD processing and checks were pending at the time of submission; verify visibility after processing.
- No custom thumbnail was uploaded in this publishing pass.
