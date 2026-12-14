# QFold homepage

## Try the workflow in two minutes

1. Tap a channel on the video to switch the caption. **Watch demo** opens a real 27-second mobile screen recording. Choose **Try this post**. Change the iced coffee recipe in Instagram and write a question for Threads. Switch back to see the two captions stay separate.
2. Choose a Friday time, save the draft, check both previews and confirm the sample schedule. Simulate delivery, then simulate expiry. Instagram keeps its successful result while Threads asks for a new connection. Click **Open handoff** on the TikTok row. Copy the caption you edited and save the matching nine-second sample MP4.
3. Pick any of six workflow clips or play the seven-part guided tour, which includes the optional agent step.
4. Select **TikTok** in Channels and try the handoff. In Agents, try scheduling, checking results and requesting a TikTok reminder. The replies are scripted examples. In a real setup the external agent needs permission and a recurring check for reminders.
5. Choose an alert companion and try the inbox. Use the desktop and mobile walkthroughs for a longer look at the private app. Recordings use earlier versions and simulated posts.

The landing demo uses sample media and browser memory. It cannot publish. The separate authenticated composer now offers **Copy to empty captions** and three shortcuts for tomorrow in Lagos. Copying preserves existing text and updates length counters. Each channel still needs its own review. A time shortcut fills the form without scheduling the post.

## What the reference taught us

[Profaily](https://useprofaily.com/) leads with the scheduling job, shows the software in use and explains how an upload becomes several posts. Its [MCP page](https://useprofaily.com/mcp) pairs each user request with a concrete outcome. QFold follows that teaching pattern with its own artwork, sample content and recordings. The focus here is a solo creator. No signup, agency tiers or invented customer claims.

The most useful distinction for QFold is a visitor can deliberately break a sample connection. They can see exactly what remains published, what needs attention and what to do next. The channel guide separates direct connectors, manual handoffs and metered access that starts off. Direct means a connector exists and needs a configured, authorized account. Real delivery has not been verified.

[Profaily's connection guide](https://useprofaily.com/help/connect-tiktok) says TikTok has approved its app for public posting and that it requests user.info.basic and video.publish from each user. That is the vendor's statement. We did not inspect its backend or test a live account. A scheduling service can save a user's instructions and submit an authorized request when due. The agent can request a schedule through MCP. The platform grants publishing permission to the application and account.

[TikTok's Direct Post documentation](https://developers.tiktok.com/docs/en/content-posting-api-get-started/) requires approval and user authorization. Its [intended-use rules](https://developers.tiktok.com/docs/en/content-sharing-guidelines/) exclude internal tools for posting to accounts managed by the developer or their team. QFold therefore prepares a video and caption for manual posting. An agent can relay a due reminder. TikTok's own scheduler is a separate option where available. A future public product would need a fresh eligibility review, the required consent and audience controls and TikTok's approval before promising direct publishing.

## What to improve next

- Offer reusable weekly slots with a preview of the next free dates. Never move existing posts without confirmation. The current shortcuts only fill tomorrow's time.
- Add a per-channel preflight screen with a crop preview and reasons a file needs changing. Start with Instagram Reels and YouTube.
- Let an agent propose a week of posts for owner review, with an explicit confirmation for each batch. Keep agent keys revocable and manual destinations outside automatic delivery.

## Editing and testing

Edit the copy, destination guide and FAQ in templates/welcome.html. Layout and theme rules live in static/welcome.css. Sample state and dialog controls are in static/welcome.js. The film and portrait are static/day.mp4 and static/creator.webp. The tour shares templates/home.html, static/story.js and static/story.css with the landing page. Update preview.py's media list when adding files.

Run the README setup, then use python -m pytest -q and python mobile.py with system Chromium and Playwright. test_home.py exercises the hosted desktop and phone demos and a portable, offline copy. mobile.py checks a temporary owner account, the caption shortcut, Lagos scheduling from a New York browser, and a dry-run worker. Run python preview.py to regenerate the portable HTML files. Keep the two optional gallery recordings beside the desk folder when extracting the source bundle.


## How the handoff works

[Profaily's TikTok overview](https://useprofaily.com/tiktok) describes two approval decisions. A team can require a producer to sign off before scheduling. The TikTok user also chooses available privacy and interaction settings. An agent can prepare or request the schedule through MCP. It inherits neither the platform's approval nor the creator's authorization.

The usual eligible Direct Post flow is to obtain authorization for video.publish, check creator settings, record the user's choices and explicit consent, and keep the scheduled job on the app server. When due, the app initiates the publish request, transfers the file and tracks the returned publish ID until TikTok reports an outcome. This explains the possible architecture. Profaily has not disclosed its job runner to us.

[TikTok app review](https://developers.tiktok.com/docs/en/app-review-guidelines) asks for a complete website with visible privacy and terms pages, an explanation of each requested scope and an end-to-end demonstration using the sandbox for first review. Public posting requires the relevant Direct Post audit. Eligibility depends on intended use. A new homepage alone does not make an internal scheduler eligible.

[TikTok's Upload API](https://developers.tiktok.com/docs/en/content-posting-api-reference-upload-video) is a separate option for authorized apps with video.upload. The creator receives an inbox prompt and must finish posting inside TikTok. QFold currently uses local file download and caption copy. It does not send to TikTok’s inbox. [TikTok’s native scheduler](https://ads.tiktok.com/business/en-US/blog/introducing-video-scheduler-now-you-can-plan-tiktoks-in-advance) may also be available from TikTok's uploader.

## Record the workflow again

With Python dependencies, Playwright, Chromium and FFmpeg installed, run `python record_workflow.py` from desk in a fresh process. This records a temporary local dry-run instance. It uses static/latte.mp4 as the input, sets the upcoming Friday at 20:00 Lagos time, advances the temporary job clock, checks both simulated publications and verifies that the downloaded video stream matches the input. The resulting static/workflow.mp4 is a silent edited screen recording with touch markers. The browser supplies timed descriptions from static/welcome.js. Adjust the cue times if the recording changes. Run `python preview.py` after media edits and restart the sample server.

The recipe is an edited video of the existing QFold campaign stills, with the original campaign soundtrack. Its creator is an illustrative persona. All posts in the recording are simulated. Older guided-tour clips use the independent mountain example.
