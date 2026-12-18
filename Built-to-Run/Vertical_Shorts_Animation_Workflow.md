# Built to Run — Vertical Shorts Animation Workflow

## Format
Produce 60–90 second 9:16 engineering Shorts when the explanation warrants it. Keep the existing 90-second maximum. Use a factual hook, a clear problem, a visual explanation and a brief relevant follow prompt. Verify claims against primary project or engineering sources. Follow Daily_Five_Shorts_Autopilot.md for the current growth strategy and YouTube Studio publishing route.

## Production sequence
1. Write and approve the narration and timed scene list. Keep a single consistent narrator.
2. Create the Videosly draft with accurate, consistent images. Record scene IDs, durations and narration.
3. Generate moving footage for each scene using an available image-to-video editor or a procedural animation renderer. Preserve the source framing and machinery design. Specify physical actions such as rotating cutterheads, moving slurry and trains. Camera motion alone does not demonstrate mechanical motion.
4. For procedural animation, extract source frames, remove or crop burned-in captions, render motion to silent 9:16 clips, and concatenate clips in scene order. Check that the cropped composition still works. Keep a time map of clip start and end points. For image-to-video tools, use the original clean images when available and review for changes to the machine.
5. Upload the silent footage to Videosly with videosly_upload_media. For local files, request an upload URL with filename, MIME type and byte size, PUT the bytes with the returned headers, then finalize with uploadId. Retain the returned media ID. Videosly accepts clips up to 50 MB.
6. Once the draft is ready and any render has finished, use videosly_edit_video with replace_picture for each scene. Supply the uploaded media ID and the scene's start and end in seconds. Leave clip volume muted to preserve the approved narration. Batch operations and use an idempotency key. Poll the edit status before rendering.
7. Check scene alignment, no blank frames, correct machine geometry, legible captions and narration clarity. Keep music quiet. Check the final frame and CTA.
8. Call videosly_render_video only after replacements are applied. Poll videosly_get_video until mp4Status is completed or failed. Review the exported MP4. Prepare title, description and tags for YouTube Shorts. Publishing requires explicit authorization.

## Automation and recovery
An agent with connected Videosly tools and a local rendering environment can orchestrate these steps. The editor and local renderer are separate dependencies. A VideoExpress connection is not guaranteed. If unavailable, use a local procedural renderer for diagrams and record the visual limitations. For external image-to-video tools, use their supported API or a manual handoff when no API is connected. Do not report an automatic integration that has not been tested.

Store the video ID, media ID, scene time map, edit ID and export URL with each job. Retry transient failures with backoff. Do not duplicate uploads or edits after an uncertain response. Check current status first. If a render is already running, wait for completion before editing. If a clip is shorter than its scene, regenerate it or intentionally loop a suitable motion. Avoid frozen last frames.

## Yangtze example
The 42.3-second draft used eight scenes and Owen narration. A procedural clip was made from extracted frames with cutter rotation, slurry particles and subtle camera movement. These are 2.5D effects and may have cropped framing or distortion. More complex machinery movement needs dedicated image-to-video generation and review. The uploaded clip is silent. The Videosly draft retains the original narration.

## Verified handoff correction
The combined clip with start/end selections produced repeated footage in the Yangtze export. Upload each scene as its own MP4 instead. Replace each scene with its own media ID and omit start/end. Check the rendered file at every scene boundary. The prototype outputs clip0.mp4, clip1.mp4 and so on alongside the combined preview. Upload those individual files. This correction is essential for the tested workflow.

## Distinctiveness review
Before rendering, compare the script and storyboard with recent published and scheduled episodes. Require a distinct technical question, project-specific details and an original visual explanation. Let the mechanism determine scene count, timing and transitions. Use close-ups, cutaways, comparisons or labeled diagrams where they clarify the process. Hold shots long enough to understand the explanation. Avoid recycled footage and repeated narration.
After rendering, watch the full export for accurate motion, geometry, audio, captions, black frames and pacing. Hold and repair weak or repetitive work. Publish through YouTube Studio under the current workflow. Review weekly analytics and record lessons for the next batch.

## Verified December 2026 local assembly route
VideoExpress image-to-video jobs can be submitted from its Media Library using the original vertical scene images. Respect its concurrent render limit and wait for jobs to finish. Download the individual rendered clips. When the Videosly edit connector is unavailable, assemble the clips locally in scene order with the approved narration and music from the Videosly quick render. Remove any clip audio. Add readable timed captions and original labeled motion diagrams for key mechanisms. Use FFmpeg to normalize vertical dimensions and check scene boundaries, runtime, black frames and audio levels. Keep a distinct voice and caption style for each episode. Verify the final export in Studio before scheduling. Record this fallback and any remaining visual limitations in the dated log.


## Additional creative style reference

- Reference: https://www.youtube.com/shorts/qU8tAoXheec
- Review when accessible and adapt general visual presentation, animation, framing, pacing, storytelling and caption techniques to original engineering episodes. Do not copy footage, scripts or distinctive assets. If inaccessible, log the limitation and continue the existing workflow. This is a style reference only; all existing production and release gates remain unchanged.
