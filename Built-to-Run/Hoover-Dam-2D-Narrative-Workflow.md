# Built to Run — 2D Narrative Documentary Workflow
Revision date: 2026-12-08

A reusable workflow for 7–8 minute, landscape 16:9 history and engineering documentaries. Use the tools in this order:

**Artistly** for a coherent visual storyboard and scene artwork → **CloneVoice.AI** for the approved narration → **VideoExpress** for animation, editing, review, and export.

Adapt the subject, narration voice, visual style, and runtime to each episode. This workflow is based on the Hoover Dam episode “The River They Had to Move” and keeps its visual treatment illustrative rather than presenting generated images as archival footage.

## 1. Lock the episode brief

Record the topic, viewer, single central question, takeaway, target length, aspect ratio, visual style, voice, and CTA before production.

- Default for Built to Run: 7–8 minutes, 16:9 landscape, 1920×1080 export.
- Build a story with a sharp **hook**, a clear **problem**, the engineering or historical **solution**, the human and long-term consequences, and a direct **CTA**.
- Promise one useful answer. Avoid calling an idea viral; optimize for a compelling question, clear explanation, and audience retention.
- Research key dates, people, measurements, construction sequence, and disputed claims. Keep a short source and fact-check note with the episode.
- Mark AI-generated historical scenes as illustrative. Do not imply they are archival photographs or footage.

## 2. Script and narration — CloneVoice.AI

Write narration for a natural spoken pace and estimate runtime from the recorded voice, not word count alone. Organize it into beats that can be matched to visuals.

A practical 7–8 minute arc:

| Approx. time | Story beat |
| --- | --- |
| 0:00–0:25 | Hook: striking stakes, question, or contradiction |
| 0:25–1:15 | Problem: what people needed to solve and why it was difficult |
| 1:15–3:00 | Place, people, historical context, and constraints |
| 3:00–5:40 | How the solution was designed and built, in clear steps |
| 5:40–6:50 | How it works and what changed afterward |
| 6:50–7:35 | Consequences, trade-offs, legacy, and viewer takeaway |
| 7:35–8:00 | Concise CTA and channel close |

The timings are flexible; let the approved script determine actual scene durations.

- Use CloneVoice.AI to create the approved narration in the selected authorized voice.
- Listen for pronunciation, pacing, noise, clipped words, and unnatural emphasis. Revise the script before regenerating when possible.
- Save one clean narration master. Unless a different format is requested, use one continuous narration track in VideoExpress and keep generated visual clips silent.
- Do not duplicate narration inside scene clips when a master track is already on the timeline.

## 3. Storyboard and landscape artwork — Artistly

Create a scene list before generating images. Each row should state the narration cue, story purpose, period/location, subject, composition, lighting, and camera idea.

- Set every artwork request to **landscape 16:9**.
- Keep a consistent illustrative 2D documentary look, palette, and scale throughout the project.
- Make images specific to the words being spoken. Prefer a new angle or meaningful diagram when the story changes; do not fill time with unrelated or repetitive pictures.
- Plan varied coverage: wide establishing view, medium action, close detail, overhead/map or cutaway when it clarifies engineering.
- Specify motivated lighting and readable contrast: warm desert daylight or work lights for construction, controlled shadows for depth, and no clipped highlights that erase detail.
- Label maps and schematics clearly; check geography and engineering details against research.
- Keep approved artwork organized by scene ID. If an image is revised, replace it in the matching scene and verify the timeline update.

## 4. Animate and assemble — VideoExpress

1. Set the project canvas to **Landscape 16:9** before adding media.
2. Place the clean narration master at timeline zero.
3. Make every still image a motion shot: select the exact approved 16:9 artwork, generate a silent image-to-video clip from it, and match the clip to its narration beat. Use complementary camera moves for a long beat so the still does not remain frozen for most of the scene.
4. Keep prompts visual-only: no dialogue, narration, music, or sound instructions. Preserve the Artistly reference composition, style, period details, and landscape framing.
5. Give each shot one controlled, motivated camera path: slow push-in for a reveal, lateral track for scale, crane or aerial drift for geography, and a close insert for a mechanism. Avoid repeating the same pan on every shot.
6. Use transitions to signal a real change in time, place, or explanation. Keep them brief and unobtrusive.
7. Use explanatory labels, maps, diagrams, or a restrained CTA card only where they help the viewer. Keep essential text within safe margins and readable on mobile.
8. Cover the full narration from the opening frame to the final spoken line. A timeline that looks populated near the end is not proof that every earlier section is covered.

### Repairing blank spans without shifting narration

- Scrub the timeline and mark every black interval with its start and end time. Check scene boundaries, not just a few broad sample points.
- Place relevant silent motion clips on a separate visual track over each uncovered interval. This preserves the continuous narration timing and avoids rippling or shifting later scenes.
- Match the fill shot to the line being spoken: tunnel/diversion for river routing, construction workers or concrete for the dam build, cooling-pipe cutaway for heat control, generators for power, transmission lines for distribution, and reservoir/aerials for the finished dam.
- Do not stretch a short video until it freezes or loops visibly. Use another distinct shot or a new silent image-to-video clip to cover the remaining seconds.
- After each insertion, scrub the start, middle, and end of the repaired interval. Wait once for preview decoding if a frame first appears black; if black remains, replace or reposition the clip.
- If a text animation template renders on an opaque black background, treat it as a short full-frame end card only. Do not place it over an active scenic shot. Keep the spoken CTA audible and ensure the end card begins only in the final seconds.

## 5. QC pass: story, picture, sound, and export

Review the actual timeline, not just the asset library.

- **Hook:** verify the first spoken sentence is intact, begins cleanly, and is paired with the strongest relevant opening image.
- **Coverage:** inspect opening, middle, ending, and every suspected gap. Scrub the full timeline or play it end-to-end when available. Remove black gaps, frozen frames, accidental overlaps, and unrelated imagery.
- **Story:** verify every shot supports its narration cue and the historical sequence is understandable.
- **Lighting and color:** check readable subjects, consistent exposure, natural contrast, and continuity between shots.
- **Camera and motion:** check horizon stability, coherent motion direction, useful angle variety, no abrupt reframing, and no motion that contradicts the narration.
- **Audio:** listen for clipped narration, excess noise, duplicate voice, and music or clip sound overpowering speech. Keep narration dominant.
- **CTA:** confirm the spoken CTA is present and the end card, if used, lands in the final seconds without cutting off narration.
- **Format:** confirm landscape 16:9, intended runtime, and 1920×1080 MP4 export settings.
- Save after edits. Treat an export as complete only when it appears in My Videos; review the exported file through its ending before calling the episode finalized.

## 6. Handoff and status language

Track these states separately:

1. Script and facts approved
2. Artistly storyboard/artwork ready
3. CloneVoice narration ready
4. VideoExpress timeline assembled and QC reviewed
5. Project saved
6. Export queued/rendering
7. Export complete and reviewed
8. YouTube upload package ready

Never describe a queued render as a finished export. If the export cannot be opened or reviewed, report that limitation and keep the project saved for continuation. Any timeline edit after an export requires a new export and review.

## Hoover Dam run note — 2026-12-08

- Project: **Hoover Dam — The River They Had to Move | Built to Run**.
- Canvas: Landscape 16:9; narration remains on one continuous track.
- The user requested that all black gaps be covered with relevant animated clips and that the still images be animated.
- Timeline review confirmed an early black span around 0:14–0:19 and identified additional gaps later in the cut. Relevant motion clips were placed on a separate visual track around the opening to preserve narration timing; a new 2D high-scaler image-to-video animation was generated.
- The CTA template renders on a black background; keep it as a short intentional final card, not as an overlay across dam footage.
- Previous High-quality FullHD MP4 export was queued before this latest repair pass and is stale. Re-export and review after all gaps and still-image animations are complete.
- Resume by auditing the remaining timeline to the end, replacing the still-image holds with matching motion clips, verifying no black frames or sync drift, saving, and exporting a new MP4. Do not mark the project finished until the new export is reviewed.

### Current repair status — 2026-12-08

- Saved a repair copy in VideoExpress as **Hoover Dam — The River They Had to Move | Built to Run — Gap Repairs**.
- Added silent Hoover-specific motion clips on a separate visual track at the opening, around 0:53 and 1:26, across the diversion/concrete/powerhouse middle, through later reservoir and transmission beats, and into the final scenic bridge before the CTA.
- Preview checks displayed Hoover visuals at 3:56, 4:01, 4:35, 5:29, 6:37, and 8:06. The black CTA card appeared at 8:19 and remains only at the ending.
- Media selected from the Hoover-specific 2D batch. Do not use the unrelated 3D underwater video assets or unrelated Artistly images in the shared media library.
- This is an in-progress repair, not a completed QC pass. Review every timeline interval end-to-end; visible overlays and sampled preview frames do not prove all gaps are closed or every still has sufficient motion.
- Keep the continuous narration timing fixed. Check the narration track and sync during final playback.
- The new edits have been saved, but no fresh export has been produced and reviewed. Re-export only after the full gap and still-motion audit; verify the rendered MP4 through its ending before marking the episode final.

#### Latest gap check — 2026-12-08

- Continued scrubbing the timeline and inserted additional silent Hoover visuals over detected black spans around 1:58, 4:04, and 6:40 without moving the narration timing.
- At 6:40, the preview displayed the Hoover Dam aerial after the added clip. Around 7:24–8:17, the preview showed relevant Hoover imagery and the CTA appeared as the intended end card near 8:17–8:19.
- Save confirmation was shown for the repair copy after these insertions.
- Some sampled timeline seeks (including 4:04) continued to show black after one insertion; the editor preview may fail to decode or the clip may not be covering the exact frame. This remains a known unresolved point requiring direct playback or exported-frame verification.
- The current timeline view showed the narration lane blank. Narration presence and sync are therefore **unverified** in this saved copy; confirm the actual audio before export.
- Do not export or call this finished until the 4:04 point is resolved, the narration track is confirmed, the remaining timeline is scrubbed continuously, all stills are checked for motion, and a fresh export is reviewed end-to-end.

#### Continued gap audit — 2026-12-08

- Rechecked the 3:12–3:29 span and added additional silent 2D concrete/dam visuals on the top visual track, where they can cover black clips or gaps on lower tracks.
- Rechecked the 4:04–4:28 interval; after starting playback to let the editor decode, relevant Hoover Dam aerial and construction visuals appeared at 4:04, 4:09, 4:17, and 4:24. Added a top-layer visual bridge around 4:24.
- Rechecked 4:54–5:38. Relevant concrete water-control footage appeared at 4:54; additional top-layer Hoover footage covered 5:00–5:19, and an aerial overlay showed at 5:33 and 5:38.
- The pattern indicates that a black frame may be a decoding delay or a higher layer covering lower-track footage; verify by starting playback and checking the topmost video track before inserting more clips.
- The timeline was saved again successfully after these edits. End-to-end playback, narration presence/sync, all other gaps, and a fresh export remain unverified; do not mark this edit final until those checks pass.


#### Parallel review and follow-up — 2026-12-08

- Three parallel audits separated likely playback decode delays from unresolved black spans, reviewed narration uncertainty, and confirmed the workflow's unfinished/export-pending status.
- The 4:04 and 8:31 black preview reports cleared after playback/decode; 8:31 visibly showed the Hoover reservoir with CTA. Do not classify a transient seek frame as a real gap until playback is checked.
- At 3:12 playback showed the diversion tunnels. Around 3:20 a black preview was followed by a Hoover construction frame at 3:38 after adding top-track footage; the interval still needs start/middle/end playback verification.
- Affected work was saved in VideoExpress. Track 2 still appears empty, so narration presence and sync remain unverified. Check the audio panel and listen during playback before export.
- Keep the target at 7–8 minutes; verify the actual ending and CTA placement after the repair clips, since edits may extend timeline duration.
- No full-length playback or fresh reviewed export has been completed. Continue interval-by-interval playback, repair only persistent black, verify narration and runtime, save, then export and watch the render through its ending.


## Reusable 2D narrative production standard — added 2026-12-09

Apply this standard to future Built to Run episodes and to the current Hoover Dam repair:

- Keep the final composition in 16:9 landscape at 1920×1080 unless the episode brief explicitly changes it.
- Generate every scene as purposeful animation. Still artwork is a reference/source for motion, not a substitute for a finished animated clip.
- Use one consistent 2D documentary treatment, with locked visual references, period continuity, and no unrelated media.
- Match each visual to the exact narration cue. Use varied motivated camera paths: push-in, lateral track, crane/aerial drift, overhead/map, and close detail.
- Use deliberate lighting and exposure continuity. Check that subjects remain readable and that transitions do not create abrupt color or brightness changes.
- Keep narration dominant. Remove unnecessary background noise and reduce music or clip audio so it never masks the voice.
- Inspect the entire timeline for black frames, blank spans, frozen stills, repeated motion, cut-off narration, overlapping clips, and narration drift.
- When a gap is found, add a relevant silent motion clip on the visual layer without shifting the narration. Verify the repaired interval at its beginning, middle, and end.
- Do not call the episode complete until the timeline is saved, the fresh export is produced, and the exported MP4 is reviewed through the final CTA.

