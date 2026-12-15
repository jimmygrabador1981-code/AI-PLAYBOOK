# Hidden Mechanics: Miniature World

## Purpose
Create original Filipino educational shorts about the mechanics behind everyday life. Produce 35–40 seconds in vertical 9:16 for Facebook Reels. Use a stylized low-poly 3D diorama set in a Filipino palengke and barangay. Keep the look clearly illustrated, with original designs, simple geometry and consistent pedestrians.

## Production sequence
1. Write a Filipino hook, explanation and short CTA. Check the underlying facts before generating assets.
2. In Artistly, generate a vertical establishing image first. Use it as a visual reference for subsequent shots where supported. Keep the street layout, pole, shop colors and character clothing consistent.
3. In CloneVoice Create Audio, select Paulo from the library. Generate one continuous narration file. Check Filipino pronunciation and duration before editing.
4. In VideoExpress, use Image to Video with each approved image as the first frame. Preserve the composition and designs. Generate gentle motion for each shot. Avoid text-to-video when it changes the scene.
5. Assemble the clips in VideoExpress. Mute generated clip audio, add the single narration track and trim to its actual duration. Add restrained music only if it leaves speech clear.
6. Export a vertical MP4. Watch the entire export and correct any gaps, still sections, visual drift or incorrect explanations.
7. Prepare the Facebook caption, cover text and hashtags. Publishing requires a separate request.

## Visual guide
Use warm daylight, soft shadows, muted teal and terracotta with cream highlights. Show familiar market stalls and ordinary street activity. Maintain one vendor in a teal shirt and one pedestrian in a mustard shirt. Use distinct faces and silhouettes. Keep faces unobstructed. Use elevated isometric views, slow tracking, gentle orbit and close-ups. Leave room for captions. No logos, watermarks, photorealism or Pixar styling.

## Episode 01 — Bakit Ang Gulo ng mga Kable sa Poste?
### Narration
Napatingala ka na ba sa poste sa palengke? Parang napakaraming buhol, ano? May mga kable para sa kuryente, at mayroon ding para sa internet at telepono. Habang dumarami ang bahay at tindahan, nadaragdagan ang mga koneksiyon. Minsan, may lumang kable pang naiiwan kahit may bagong linya na. Kaya nagmumukhang magulo ang poste. Pero delikado ang lumapit o humawak sa mga kable. Ipaalam sa utility kung may nakalaylay. Sa susunod, anong gamit sa barangay ang gusto mong himayin?

### Shot plan
Times are targets. Adjust cuts to the generated narration.
| Time | Image direction | Image-to-video motion |
| --- | --- | --- |
| 0–5s | Elevated view of a busy Filipino market street, foreground pole with tangled overhead lines, teal-shirt vendor and mustard-shirt pedestrian | Smooth push toward the pole, pedestrians walk naturally |
| 5–10s | Close-up of the same pole with clearly separated upper power lines and lower communications cables as a simplified illustration | Slow upward tilt, no cable deformation |
| 10–16s | Side view of market stalls and houses connected to the pole | Gentle lateral tracking, vendor hands a customer produce |
| 16–22s | Same street shown as a simple before-and-after overlay, with additional communications lines in the later view | Smooth transition between matching views, no workers touching lines |
| 22–28s | Close-up of an unused loop beside newer lines, same pole and background | Gentle orbit around the pole, keep lines fixed |
| 28–34s | Pedestrian notices a low hanging cable from a safe distance | Slow pull back, pedestrian stops and gestures from a distance |
| 34–40s | Wide isometric view of the market with clear space for a question caption | Slow crane upward, continuous natural walking |

### Artistly prompt template
Original stylized low-poly 3D miniature diorama of a Filipino barangay palengke street, geometric flat-shaded surfaces, warm daylight, soft shadows, teal and terracotta storefronts, cream accents, consistent teal-shirt vendor and mustard-shirt pedestrian, vertical 9:16 composition. [Insert shot image direction.] Clean readable silhouettes, physically connected cables, no text or logos, no photorealism, no Pixar, no floating objects.

### VideoExpress prompt template
Animate the supplied image as the first frame. Preserve the exact low-poly designs, faces, clothing, street layout and cable positions. [Insert shot motion.] Natural walking and subtle environmental motion. No morphing, new characters, moving poles, changing wires or camera jumps.

### Facebook upload package
Title: Bakit Ang Gulo ng mga Kable sa Poste?
Caption: Napapansin mo rin ba ang sangkatutak na kable sa poste? Alamin kung bakit dumarami ang mga linya sa ating barangay. Anong pang-araw-araw na bagay ang gusto mong ipaliwanag natin sa susunod?
Cover text: BAKIT ANG GULO NG KABLE?
Hashtags: #HiddenMechanics #MiniatureWorld #BarangayScience #Paliwanag #PinoyReels

## Quality checklist
- Verify 9:16 and 35–40 seconds against the actual exported file.
- Confirm Paulo is selected and the audio belongs to this episode.
- Check every frame for black gaps, frozen sections, floating objects and inconsistent faces.
- Keep captions readable and inside the screen edges.
- Explain that cable arrangements vary. Avoid implying all wires carry the same voltage.
- Keep people away from electrical cables. Recommend reporting hazards to the local utility.
- Listen for clear narration, balanced music and no duplicate clip audio.
- Save source images, animated clips, narration and final export with episode-specific names.

## Next episode
Reuse the visual guide and production sequence. Change the topic, setting details and shot plan while keeping the same visual identity.


## Episode 01 — Final repair and Facebook handoff

- The VideoExpress export contained a black section from approximately 30.24–36.28 seconds. The closing source clip returned a 404 when opened.
- The repaired master is `Hidden_Mechanics_EP01_REPAIRED_30-36s.mp4`. It runs 36.34 seconds at 1080 × 1920 with the single Tagalog narration track.
- The closing section uses a gentle camera zoom on the original Artistly scene 07. Pedestrians in that section are part of the illustration; they do not walk independently.
- The repaired export passed a full-file black-frame scan. The final 6.3 seconds also passed a per-frame luminance check. Use the repaired master for Facebook.
- Keep the original export for reference. If a fully animated ending is desired, regenerate scene 07 with Image to Video and verify the source plays before replacing the repair.

### Facebook copy

**Title** — Bakit Ang Gulo ng mga Kable sa Poste? ⚡

**Caption** — Napansin mo ba ang mga kable sa poste malapit sa palengke? Bakit parang isang malaking buhol? 🤔

Alamin kung paano nadaragdagan ang mga linya ng kuryente at internet sa ating barangay!

Anong pang-araw-araw na bagay ang gusto mong ipaliwanag namin sa susunod? 👇

**Hashtags** — #HiddenMechanics #MiniatureWorld #AlamMoBa #PinoyReels #Paliwanag #ScienceTok

**Cover text** — BAKIT ANG DAMING KABLE? ⚡

## Export checks for future episodes

1. Open each generated clip and confirm it plays through its end before assembly.
2. Export, then inspect the actual MP4 from start to finish, especially the last 10 seconds.
3. Run a black-frame scan on the exported file using FFmpeg, for example `ffmpeg -i final.mp4 -vf "blackdetect=d=0.04:pix_th=0.10" -an -f null -`.
4. Verify duration, dimensions and audio with ffprobe. Check the narration ends cleanly and there are no unintended gaps.
5. If a source clip is unavailable, use a gentle camera move on the matching original illustration as a temporary repair. Scan and visually inspect the new export again.


## Episode 02 — Bakit May Bilog na Kable sa Poste?

### Direction
Filipino market miniature, 9:16, warm daylight, teal and terracotta. Retain the mustard-shirt pedestrian and teal-shirt vendor. Add a tan aspin, orange tabby and green-and-cream tricycle as background activity.

### Narration
Voice selected in CloneVoice — Paolo Navarro, Tagalog. Generate a new single audio file for each episode.

Napansin mo ba ’yung bilog na kable sa poste? Bakit kaya may nakapulupot na parang lubid? Sa ilang linya ng internet, may sinasadyang itirang ekstrang haba ng fiber cable. Kapag kailangang ayusin o pagdugtongin ang linya, magagamit ng mga technician ang ekstrang kable. Kaya minsan, ang bilog na nakikita mo ay nakalaang reserba para sa maintenance. Huwag itong hawakan. Delikado ang mga kable sa poste. Anong iba pang misteryo sa barangay ang gusto mong malaman?

### Shot sequence
| Shot | Direction |
| --- | --- |
| 01 | Push toward the cable coil above the market |
| 02 | Track the pedestrian and dog |
| 03 | Gentle orbit around the pole |
| 04 | Close-up of the loop |
| 05 | Close-up of the cable reserve |
| 06 | Track the tricycle and cat |
| 07 | Pull back to the market for the CTA |

### Editing and quality control
Generate each shot from the approved image using image-to-video. Download completed clips individually if the editor export leaves gaps. In this episode the final cut was assembled locally from the seven VideoExpress clips and a single CloneVoice track, with short Filipino labels. Generated clip audio was excluded.

The final master `Hidden_Mechanics_EP02.mp4` is 38 seconds at 1080 × 1920. A full-file FFmpeg blackdetect scan reported no black intervals at the tested threshold. Audio volume measured approximately -20 dB mean and -2.2 dB peak. Inspect visual continuity and the ending after every export. Keep final and source assets separately.

### Facebook package
Title — Bakit May Bilog na Kable sa Poste? 🤔

Caption — Napansin mo rin ba ang bilog na kable sa poste malapit sa palengke? Sa ilang linya ng internet, may ekstrang fiber cable na nakapulupot para magamit kapag kailangang ayusin ang linya. Huwag hawakan ang mga kable sa poste. Delikado ang mga ito. Anong ibang misteryo sa barangay ang gusto mong malaman? 👇

Hashtags — #HiddenMechanics #MiniatureWorld #AlamMoBa #PinoyReels #Paliwanag #BarangayScience

Cover — BAKIT MAY BILOG NA KABLE?

Publishing remains manual.


## Episode 03 — Bakit May Nakalaylay na Hawakan sa Jeep?

- Setting — Busy Filipino jeepney terminal in warm morning light, with workers, student, vendor and street animals.
- Voice — Paolo Navarro, Tagalog, one continuous narration.
- Visuals — Original low-poly miniature. Show a modern jeepney interior, a securely held strap, and standing passengers only where permitted.
- Explanation — Inertia makes the body tend to maintain its prior motion as the jeep accelerates or brakes. The strap provides support for balance.
- Motion — Generate image-to-video clips for the terminal, interior and strap close-up. Add animated keyword labels and directional arrows showing relative body motion during acceleration and braking. The arrows are a simplified schematic.
- Editing — Four VideoExpress clips were assembled locally with cropped interior shots for the two examples. Generated clip audio was excluded. Text and arrows were added during the final edit.
- QC — Final master `Hidden_Mechanics_EP03.mp4` runs 38 seconds at 1080 × 1920. Full-file black detection found no black intervals at the tested threshold. Audio measured -20.2 dB mean and -2.7 dB peak.
- Handoff — Save the MP4, cover and Facebook caption package. Publishing remains manual.


## Episode 03 — Final animated hand repair

- The standing passenger with the red bag had a stray hand behind his head. The first repair used camera movement on a still image, which left the character motionless.
- Remove the stray hand from the source artwork. Crop the corrected image to 9:16 without baked-in text, then use VideoExpress Image to Video.
- Generate separate shots for natural passenger sway, acceleration and braking. Keep the passenger's own hands anatomically consistent and prohibit extra limbs in the motion prompt.
- Inspect frames throughout each generated clip for stray hands, face drift and bag deformation. The three replacement clips were retimed to 5, 6 and 6 seconds and assembled with the remaining shots.
- Preserve the single Paolo Navarro Tagalog narration, animated labels and directional arrows. Exclude generated clip audio.
- Use `Hidden_Mechanics_EP03_Animated.mp4` as the final master. It is 38 seconds at 1080 × 1920. The full-file black-frame scan found no black intervals at the tested threshold. Audio measured -20.2 dB mean and -2.7 dB peak.
- Visually verify character movement in the exported video. A zoom or pan on a still image is only a temporary fallback and must be disclosed as such.
- Facebook publishing remains manual.
