# Built to Run — Daily Five Shorts Autopilot

## User authorization
Produce and publicly publish five distinct vertical YouTube Shorts per day to Built to Run. Each must be at most 90 seconds. Use Asia/Riyadh for the daily schedule. The user authorized ongoing publication. Keep other social channels untouched.

## Daily sequence
1. Research current engineering and infrastructure topics. Rank five using observed recent views and dates where available, project milestones, visual appeal and channel fit. Label estimates honestly. Check the channel and Videosly history for duplicates.
2. Write original English scripts with a hook, problem, solution and CTA. Verify factual claims using project owners or primary engineering sources. Target 35–70 seconds and enforce the 90-second maximum.
3. Create 9:16 Videosly drafts with a consistent male documentary narrator. Follow Vertical_Shorts_Animation_Workflow.md. Prefer original clean source images and image-to-video animation. Upload separate silent clips per scene, replace the stills and retain narration.
4. Check each edit, render, inspect the exported video at scene boundaries and check audio, motion, captions, factual accuracy and black frames. Retry failed scenes without creating duplicate posts.
5. Publish publicly to the connected Built to Run YouTube channel with relevant title, description, tags and synthetic-content disclosure where applicable. Check the published status and record the YouTube URL.
6. Save the daily topic list, sources, scripts, video IDs, media IDs, post IDs and URLs in a dated GitHub file. If a connection, quota or render fails, record the failure and resume from the last successful stage. Never duplicate an uncertain post.

## Operational status
The Videosly connector reported CONNECTION_OUT_OF_DATE on 16 December 2026. Reconnect Videosly in app settings, then start a new chat. Enable social publishing permission. The recurring automation was not created while the connector was unavailable.

## First batch
Five illustrated local fallback videos were rendered. They use procedural graphics and synthetic male narration. Their local files are saved to ChatGPT Library. They have not been published to YouTube. The earlier Yangtze short was already published and must be excluded from duplicate uploads.

The local fallback renderer is in tools/illustrated_shorts_renderer.py. Its graphics are simple explanatory diagrams. Adapt the scene motion and visuals for each topic before production. Videosly upload integration must be verified with the current connector.


## YouTube Studio publishing route (current)

Use YouTube Studio directly for publication and scheduling. Videosly remains a production and export tool only. Do not call Videosly's social posting or scheduling tools for new uploads. This avoids its scheduling limit while respecting YouTube's own account limits.

1. Export the final checked MP4 from the production workflow. Download it to a local file accessible to the browser upload dialog. If only a remote URL is available, transfer it through an authorized download route. Verify the file plays and matches the intended video.
2. Open https://studio.youtube.com/channel/UCUzbrXUznsd9C_LcngwX8-A/content in the signed-in browser. Verify the channel is Built to Run. Use the browser connector where available. If sign-in or file selection requires manual interaction, hand off that specific step and record the blocker. Never store credentials in GitHub.
3. Check Studio Content, including scheduled and private videos, for the same title or video. Also check Videosly publishing history and the daily log. Preserve existing scheduled posts. Skip duplicates and reconcile uncertain uploads before retrying.
4. Select Create → Upload videos and choose the finished MP4. Enter the approved title, description and tags. Set the accurate audience and synthetic-content disclosure as applicable. Wait for upload and checks. Review visibility and metadata.
5. For new uploads, use Studio Schedule with Asia/Riyadh, noon and 6 PM where slots are free. Follow the current two-per-day cadence unless the user changes it. If the user explicitly requests immediate publication, select Public. Schedule overflow on subsequent days.
6. Verify the Studio visibility and scheduled time or public URL. Record the video ID, file identity, YouTube URL, timezone, schedule and status in the dated GitHub log. Never report success from an upload dialog alone.
7. On a browser, authorization, quota or transfer failure, save the remaining queue and exact blocker. Resume from verified state on the next run without duplicating uploads.

Browser-based automation depends on a signed-in Studio session and an available file-upload capability. This workflow does not establish a permanent Google API connection. For unattended operation without a browser session, a separately configured YouTube Data API OAuth integration and appropriate Google project permissions would be needed.
