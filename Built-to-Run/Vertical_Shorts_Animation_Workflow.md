# Built to Run — Vertical Shorts Animation Workflow

## Format
Produce 30–60 second 9:16 engineering shorts. Use a factual hook, a clear problem, a visual explanation and a short follow prompt. Verify claims against project or engineering sources.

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
