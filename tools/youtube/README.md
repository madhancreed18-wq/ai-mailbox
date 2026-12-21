# YouTube upload from the PC (Google Cloud, no vidIQ)

**Set up once**
1. console.cloud.google.com → new project → enable **YouTube Data API v3**.
2. OAuth consent screen: External, then **Publish app** ("In production"). In "Testing", Google ends the sign-in after 7 days.
3. Credentials → OAuth client → **Desktop app** → download the JSON.
4. Save it as `%USERPROFILE%\.factorydecode\client_secret.json`. Never put it in this repo: the repo is public.
5. Double-click `login.bat` and choose the Factory Decode Tamil channel. Google warns that the app is unverified, because it is your own private app.

**Each video:** drag its `upload.json` onto `upload.bat`, check the summary, type `YES`. It uploads as private, and YouTube makes it public at `publish_at` even if the PC is off.

**Community posts:** the API's `posts` method is a partner-only pilot (Nov 2026; general access planned for 2027), so these are scheduled on YouTube itself. Drafts: `community/`.
