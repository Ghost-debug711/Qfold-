# TikTok scheduling for private QFold

Reviewed official TikTok documentation on 14 December 2026.

**What works for this setup**  
A scheduling-enabled agent can schedule the handoff for a saved TikTok MP4 draft. The server moves it to manual when due. Orbit can flag the event inside the open workspace. A connected agent with a recurring task, notification capability and storage can poll the reminders tool and send the owner a reminder once per job ID. QFold supplies the MP4 and caption. The owner posts in TikTok and confirms it in QFold after publication. These boundaries are implemented in desk/agent.py, desk/worker.py and the Planner.

**Native TikTok option**  
[TikTok Video Scheduler](https://ads.tiktok.com/business/en/blog/introducing-video-scheduler-now-you-can-plan-tiktoks-in-advance) documents scheduling on TikTok's own web uploader, 15 minutes to 10 days ahead for eligible accounts. If the option appears in the account, the owner can prepare the file in QFold and set a date and time in TikTok ahead of the actual post. QFold does not create or track that external schedule. Confirm the post in QFold only after it goes live.

**Why the ad stops at a reminder**  
[TikTok's Content Sharing Guidelines](https://developers.tiktok.com/doc/content-sharing-guidelines/) under Direct Post API, Intended Use, require broad audience availability and explicitly exclude a utility for uploading to accounts managed by you or your team. This project is exactly that private use case. Giving an agent access does not change the app's eligibility. The same guidelines require creator control and express consent before sending media.

[Direct Post setup](https://developers.tiktok.com/doc/content-posting-api-get-started/) requires scope approval, user authorization for video.publish and an audit for public posting. [Direct Post API](https://developers.tiktok.com/doc/content-posting-api-reference-direct-post/) describes publishing, without a native future publication field in the reviewed endpoint. The absence of a field alone does not prevent an eligible application from running its own scheduler. The intended-use restriction is the key issue for QFold.

[Upload API](https://developers.tiktok.com/doc/content-posting-api-reference-upload-video/) uses video.upload and requires the creator to open the inbox notification in TikTok and complete the post. It does not provide unattended publication. QFold currently uses a local download handoff.

A future broadly available app would have to be assessed separately. No TikTok account or partner permissions were tested.
