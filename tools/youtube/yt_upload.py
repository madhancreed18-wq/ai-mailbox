"""Upload a finished video to Factory Decode Tamil and let YouTube publish it at a set time.

  python yt_upload.py login          sign in once (opens the browser)
  python yt_upload.py check JOB.json validate only, uploads nothing
  python yt_upload.py JOB.json       validate, show a summary, ask for YES, then upload

The video always goes up as PRIVATE. With "publish_at", YouTube makes it public at that time,
even if this PC is off. Without it, the video stays private.
Sign-in files live in %USERPROFILE%\\.factorydecode, never in this (public) repo.
"""
import json, sys, time
from datetime import datetime, timedelta, timezone
from pathlib import Path

CHANNEL_ID = "UCFXN-1BK5Ns1nn3dlk1cJAg"  # Factory Decode Tamil
SCOPES = ["https://www.googleapis.com/auth/youtube"]
HOME = Path.home() / ".factorydecode"
SECRET, TOKEN, LOG = HOME / "client_secret.json", HOME / "token.json", HOME / "uploaded.json"
IST = timezone(timedelta(hours=5, minutes=30))


def load_job(path):
    path = Path(path)
    job = json.loads(path.read_text(encoding="utf-8-sig"))
    errors = []

    def find(key):
        p = Path(job[key])
        return p if p.is_absolute() else path.parent / p

    for key in ("video", "title", "description"):
        if not job.get(key):
            errors.append(f"'{key}' is missing")
    if job.get("video"):
        job["video"] = find("video")
        if not job["video"].is_file():
            errors.append(f"video not found: {job['video']}")
    if job.get("thumbnail"):
        job["thumbnail"] = find("thumbnail")
        if not job["thumbnail"].is_file():
            errors.append(f"thumbnail not found: {job['thumbnail']}")
        elif job["thumbnail"].stat().st_size > 2 * 1024 * 1024:
            errors.append("thumbnail is over 2 MB")
        elif job["thumbnail"].suffix.lower() not in (".jpg", ".jpeg", ".png"):
            errors.append("thumbnail must be JPG or PNG")
    title, desc = job.get("title", ""), job.get("description", "")
    if len(title) > 100:
        errors.append(f"title is {len(title)} characters (max 100)")
    if len(desc.encode("utf-8")) > 5000:
        errors.append("description is over 5000 bytes")
    if any(c in title + desc for c in "<>"):
        errors.append("title/description cannot contain < or >")
    tags = job.setdefault("tags", [])
    # YouTube counts separators, and quotes around tags that contain a space.
    if sum(len(t) + (2 if " " in t else 0) for t in tags) + max(len(tags) - 1, 0) > 500:
        errors.append("tags are over 500 characters together")
    job["when"] = None
    if job.get("publish_at"):
        try:
            when = datetime.fromisoformat(job["publish_at"]).astimezone()  # no offset = this PC's time
            job["when"] = when
            if when < datetime.now(timezone.utc) + timedelta(minutes=30):
                errors.append("publish_at must be at least 30 minutes from now")
        except ValueError:
            errors.append("publish_at must look like 2026-12-24T18:00:00+05:30")
    if errors:
        sys.exit("NOT uploaded. Fix these:\n - " + "\n - ".join(errors))
    return job


def body_for(job):
    status = {"privacyStatus": "private", "selfDeclaredMadeForKids": False}
    if job["when"]:
        status["publishAt"] = job["when"].astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if "synthetic_media" in job:
        status["containsSyntheticMedia"] = bool(job["synthetic_media"])
    return {"snippet": {"title": job["title"], "description": job["description"], "tags": job["tags"],
                        "categoryId": str(job.get("category_id", 27))}, "status": status}  # 27 = Education


def service(login=False):
    from google.auth.exceptions import RefreshError
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    creds = Credentials.from_authorized_user_file(TOKEN, SCOPES) if TOKEN.exists() and not login else None
    if creds and not creds.valid:
        try:
            creds.refresh(Request())
        except RefreshError:
            sys.exit("Sign-in expired. Run login.bat again.")
    if not creds:
        if not login:
            sys.exit("Not signed in yet. Run login.bat first.")
        if not SECRET.exists():
            sys.exit(f"Put the file downloaded from Google Cloud here:\n  {SECRET}")
        creds = InstalledAppFlow.from_client_secrets_file(str(SECRET), SCOPES).run_local_server(port=0)
    yt = build("youtube", "v3", credentials=creds)
    found = yt.channels().list(part="id,snippet", mine=True).execute().get("items", [])
    if not found or found[0]["id"] != CHANNEL_ID:
        name = found[0]["snippet"]["title"] if found else "no channel"
        sys.exit(f"Wrong channel signed in ({name}). Run login.bat and choose Factory Decode Tamil.")
    TOKEN.write_text(creds.to_json())
    return yt


def upload(job, yt):
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload
    media = MediaFileUpload(str(job["video"]), chunksize=16 * 1024 * 1024, resumable=True, mimetype="video/*")
    req = yt.videos().insert(part="snippet,status", body=body_for(job), media_body=media)
    done, tries = None, 0
    while done is None:
        try:
            progress, done = req.next_chunk()
            tries = 0
            if progress:
                print(f"  {int(progress.progress() * 100)} %", flush=True)
        except (HttpError, OSError) as e:
            if (isinstance(e, HttpError) and e.resp.status < 500) or tries >= 6:
                raise
            tries += 1
            print(f"  connection problem, retry {tries}/6")
            time.sleep(2 ** tries)
    vid = done["id"]
    # Record it at once, so a later thumbnail error can never lead to a second upload.
    log = json.loads(LOG.read_text()) if LOG.exists() else {}
    log[str(job["video"].resolve())] = vid
    LOG.write_text(json.dumps(log, indent=1))
    print(f"Uploaded: https://studio.youtube.com/video/{vid}/edit")
    if job.get("thumbnail"):
        try:
            yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(job["thumbnail"]))).execute()
            print("Thumbnail set.")
        except HttpError as e:
            print(f"Thumbnail NOT set, add it in Studio: {e.reason}")
    if job.get("playlist_id"):
        try:
            yt.playlistItems().insert(part="snippet", body={"snippet": {
                "playlistId": job["playlist_id"],
                "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute()
            print("Added to playlist.")
        except HttpError as e:
            print(f"NOT added to playlist, do it in Studio: {e.reason}")
    return vid


def main(args):
    HOME.mkdir(exist_ok=True)
    if args == ["login"]:
        service(login=True)
        return print("Signed in to Factory Decode Tamil.")
    if not args:
        sys.exit(__doc__)
    check = args[0] == "check"
    job = load_job(args[-1])
    log = json.loads(LOG.read_text()) if LOG.exists() else {}
    old = log.get(str(job["video"].resolve()))
    print(f"\nVideo:     {job['video'].name} ({job['video'].stat().st_size / 1e6:.0f} MB)")
    print(f"Title:     {job['title']}")
    print(f"Thumbnail: {job['thumbnail'].name if job.get('thumbnail') else 'NONE'}")
    if job["when"]:
        print(f"Public at: {job['when']:%a %d %b %Y %I:%M %p} (this PC)"
              f" = {job['when'].astimezone(IST):%a %d %b %I:%M %p} India")
    else:
        print("Public at: never (stays private)")
    if old:
        sys.exit(f"This file was already uploaded as {old}. Not uploading it again.")
    if check:
        return print("\nCheck OK. Nothing uploaded.")
    if input("\nType YES to upload: ").strip() != "YES":
        sys.exit("Cancelled.")
    upload(job, service())


if __name__ == "__main__":
    main(sys.argv[1:])
