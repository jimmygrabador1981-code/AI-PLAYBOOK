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


## Documentary engineering visual treatment (December 18, 2026)

Use the real-world stakes and engineered-response story option documented in Daily_Five_Shorts_Autopilot.md. The user-selected reference is https://www.youtube.com/shorts/qU8tAoXheec; its title and description were verified, but playback was unavailable, so the following is the original Built to Run production design. Refine any reference-specific visual assumptions only after actual playback inspection.

- Open with an immediately recognizable problem/result image and meaningful motion. Move from the situation at real-world scale to the hidden mechanism, show how the components work together and return to an outcome shot. Change shot lengths and composition to suit each engineering question.
- Use original site-specific wide shots, purposeful cross-sections, close-up views and labeled motion diagrams. Preserve important geometry and component placement across shots. For flow systems, show the direction of fluid and stages of operation; for structures, show load, motion and support paths; for machinery, show the actual working parts. Show a credible scale reference where appropriate.
- For every scene, write the source-image prompt, animation action, camera framing, narration timing and label purpose. Animate from the original image in VideoExpress with stable geometry, physically meaningful movement and silent scene audio. Add original procedural diagrams where necessary to make mechanism behavior unambiguous. Use the existing per-scene clip replacement/local assembly route and rotate caption presets and male documentary voices.
- Keep text concise and clear within the Shorts safe area. Use numbers, arrows and labels only when they teach or clarify verified claims. Give diagrams enough reading time. Use smooth, purposeful cuts and transitions, natural documentary pacing and controlled background music.
- Final QC checks: hook matches first moving image, physical mechanism is visible (camera motion alone fails), step sequence is technically coherent, important numbers/labels match verified evidence, payoff resolves the opening question, and CTA is present. Inspect full 9:16 export for timing, geometry drift, unrelated or repeated scenes, audio clarity, captions and black frames. Repair or hold failures. Use original assets and no Frameo.

The target remains 60–90 seconds, maximum 90 seconds. This is a recurring approach to vary with each episode, while preserving all previously documented animation, research and publishing gates.

## Growth experiments and mobile clarity — December 20, 2026

Apply the growth review in Daily_Five_Shorts_Autopilot.md. Design each opening around a specific moving result or problem. Plan the causal sequence before setting scene lengths. Aim for 60–70 seconds when the explanation fits, with a hard maximum of 90 seconds. Give diagrams enough time to read.

Check labels at phone size, contrast and safe-area placement. Use verified metric and US units together where helpful. Inspect the full export for a matching opening promise, accurate moving mechanism, resolved payoff and relevant spoken/on-screen CTA. Record hook type, runtime, voice and caption IDs, and test variable in the episode log. Compare retention and stayed-to-watch at matched ages where available. Repair or hold failures.

## Long-form companion production
For the twice-weekly 4–6-minute documentaries in the main workflow, use 16:9 framing and a separately researched storyboard. Plan original wide views, close-ups, cutaways and moving diagrams around the explanation. Review the entire export for factual accuracy, physical motion, geometry, narration, caption readability, black frames and CTA. Record QC and preserve the Studio schedule. The daily two-Short cap remains unchanged.
