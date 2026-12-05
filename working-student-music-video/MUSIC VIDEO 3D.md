# 3D Music Video Workflow — Working Student Project

## Purpose
Create a cinematic, emotional music video that follows the song's lyrics and message from opening to final note. Keep the visuals specific to the story, emotionally grounded, and visually consistent.

## Approved tools and source assets
- **CloneVoice.ai:** create or select one approved master song and download the complete audio.
- **Artistly.ai:** create the character reference and music storyboard.
- **VideoExpress.ai:** animate approved Artistly storyboard frames and assemble the final video.
- Use only these three services for this workflow.
- Every final scene must map to one approved Artistly storyboard scene ID. Do not add unrelated stock, text-to-image inserts, logos, watermarks, or visuals from another project.
- If a storyboard frame needs a 3D or prop correction, first correct it in Artistly. If that is unavailable, VideoExpress may create a derivative only from that exact approved frame; keep the scene ID, story beat, and composition, and reject any result that changes the story or character.
- Keep the approved Artistly source frame and its corrected derivative together in the media library. Label or record both with the same scene ID so no asset can be mistaken for another scene.

## Project lock
- **Song:** One Shift Closer — full 3:24 CloneVoice.ai track.
- **Story:** Julian, a second-year working student in Hanoi, studies at college and works part-time as restaurant service crew to support his education and finish school.
- **Format:** landscape 16:9.
- **Visual style:** 3D animated feature-film look in every frame and clip. Reject any 2D, photorealistic, or mixed-style image.
- **Location:** Hanoi, Vietnam throughout. Use recognizable, coherent urban settings: student room, college, motorbike streets, neighborhood restaurant, and night commute. Do not use countryside, fantasy woods, or unrelated settings.
- **Audio:** the full master song is the only audio source in the final timeline. All generated clips stay silent.

## Character continuity — identity lock
**Character identity is locked for the entire project.** Before generating scene assets, approve one master Julian reference sheet (consistent face views plus full-body proportions and wardrobe examples) and use that same reference for every image correction and video generation. Do not create alternate versions of Julian or allow a text-only prompt to redefine his appearance.

Use one approved Artistly character reference for Julian in every scene. Keep his face, age, wavy black hair silhouette, build, skin tone, eye shape, and defining features consistent. His ordinary student outfit and restaurant service uniform may change only when the story requires it; preserve his identity and 3D rendering style. Keep his face, age, wavy black hair, build, skin tone, and defining features consistent. His ordinary student outfit and restaurant service uniform may change only when the story requires it; preserve his identity and 3D rendering style.
- In VideoExpress modes that support a consistent-character reference, reuse the same approved reference image every time.
- In direct image-to-video modes without a separate character lock, start from the approved, corrected 3D scene frame; repeat Julian's identity and wardrobe constraints in the motion prompt.
- Do not use another project's characters or reference images. Keep background people limited to story-relevant classmates, restaurant staff, or customers, and do not shift focus away from Julian.

## Wardrobe and prop continuity
- In restaurant work scenes, Julian wears his white rolled-sleeve shirt, charcoal trousers, and plain black service apron. **No backpack, school bag, shoulder bag, satchel, or bag straps may appear while he is on shift.**
- A backpack is permitted only in storyboarded student travel or commute scenes. It must be removed before Julian enters the restaurant or starts work.
- Keep props tied to the action and lyric: books and notes for study, a bag only for school travel, and trays or bowls for restaurant service. Do not let props carry over into a scene where they do not belong.
- Before approving a clip, inspect its opening, middle, and ending frames for role-inappropriate props, wardrobe drift, or accidental bag/strap appearances. Check the whole motion, not just the still frame.
- If an animated clip contains a wrong prop, correct its exact source frame and regenerate the moving clip from that corrected 3D frame using the same character reference and explicit prop exclusions. Review the replacement before placing it over the faulty timeline clip; do not use an isolated still-image correction as the final fix for an animated scene.

## Lyrics-to-scene plan
1. **Morning preparation:** Julian ties his shoes, packs books, and leaves his modest Hanoi student room.
2. **College and effort:** show him attending class, taking notes, and carrying books through a Vietnamese campus.
3. **“One shift closer”:** move from study to his restaurant shift; show him tying his apron, serving tables, and working with tired but determined energy. Remove his school bag before the shift begins.
4. **After work:** show a night motorbike ride through Hanoi streets and his quiet return home.
5. **Late study and fatigue:** he studies under a lamp, briefly nods off, then remembers why he started and returns to his notes.
6. **Hopeful finish:** show steady progress toward graduation and a hopeful future. Use only images supported by the lyrics and storyboard.

Align scene changes with lyric sections and musical transitions. Do not use an image just to fill time.

## Production steps
1. Confirm the song title, full duration, and approved lyrics in CloneVoice.ai.
2. Write a brief message and lyric-by-lyric scene map before generating images. Prepare a prompt sheet with scene ID, lyric beat, action, camera movement, location, outfit/props, and exclusions before starting renders; this reduces rework without skipping quality checks.
3. Create or select Julian's 3D character reference in Artistly.
4. Generate the 16:9 Music Storyboard in Artistly with the 3D style and Hanoi setting stated explicitly.
5. Review every storyboard frame in order. Exclude any frame that is not 3D, breaks Julian's identity, leaves Hanoi without a story reason, contradicts the lyrics, or adds unrelated content. Regenerate or replace rejected frames in Artistly before animation. Check wardrobe and props against the scene-specific continuity rules.
6. Import only approved Artistly frames into VideoExpress. Animate each ordered scene with subtle, story-matched movement and stable character identity. Keep every clip silent.
7. For each source frame that is not already compliant:
   - Keep the source scene ID and exact story beat. Do not substitute another image.
   - Correct only what fails the brief. For a restaurant shift, remove the entire backpack and both straps, and show the plain black apron with the white rolled-sleeve shirt and charcoal trousers.
   - If using VideoExpress for the correction, use Smart Edit on that exact approved Artistly frame. Set the reference type to 3D, disable automatic prompt enhancement when it risks weakening explicit constraints, and state the same face, setting, composition, required wardrobe, and excluded props.
   - Apply VideoExpress Stylize Character with the 3D Pixar style to that corrected derivative. Save it with its scene ID. Inspect the full image for unmistakable 3D animation, identity, wardrobe, story relevance, and no bag/straps. Reject and revise any image that remains photorealistic, changes the scene, or introduces unrelated objects.
   - Use only the passing, scene-matched 3D frame as the animation source.
8. Animate the passing 3D frame with VideoExpress Image To Video. Set the render type to 3D. Write one continuous, restrained motion that advances the lyric beat; preserve face, hair, outfit, props, and setting. Explicitly request silent output, with no dialogue, sound effects, or generated music. Keep source frames and animation jobs labeled by scene ID.
9. Where a render is asynchronous, confirm the job was accepted and track it by scene ID. Use render time to prepare the next prompt or inspect the next storyboard frame. Queue the next independent job only after the previous request is visibly accepted; never confuse clip order or bypass review for speed.
10. Review each generated clip in motion before timeline placement. Verify story beat, 3D style, character identity, wardrobe, props, and scene location at the beginning, middle, and end. If a mismatch appears, regenerate a corrected 3D frame and animation, then replace the faulty clip; do not treat an attempted edit as complete until the replacement is reviewed.
11. Place the silent clips on the video track in lyric order. Place the complete CloneVoice master song once on the audio track at 00:00. Cover the full audio without gaps, frozen holds, or duplicated audio.
12. Save the VideoExpress project. Preview the opening, each lyric transition, the middle, and the ending; fix continuity or timing issues.
13. Export the final 16:9 MP4 only after the review checklist passes. Keep the project and final export for revisions.

## Final review checklist
- Every shot maps to an approved Artistly storyboard scene; any correction is a documented derivative of that exact scene.
- All images and clips use the same 3D animated style; no photorealistic or 2D frames remain.
- Julian remains recognizably the same student in every scene.
- Hanoi, Vietnam settings remain coherent across the story.
- Scenes follow the lyrics: morning, college, restaurant shift, night commute, study fatigue, renewed hope.
- Wardrobe and props match each role and action; no bag or straps appear during restaurant shifts.
- Clips are genuinely animated and have been checked in motion for consistency, including key moments throughout each clip.
- Animation runs from the first frame through the end of the song.
- Only the full CloneVoice song appears on the audio track; clips are silent.
- No unrelated images, style changes, black frames, empty gaps, or abrupt character changes.
- Project is saved and export duration covers the complete song.

## Reusable project record
For each new project, record the song title and duration, story message, character reference, location, aspect ratio, storyboard review result, animation status, final review result, and export status. Record any scene-specific wardrobe or prop exclusions. Do not mark an export complete until the final MP4 has been reviewed.
