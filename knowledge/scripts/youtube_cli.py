#!/usr/bin/env python3
"""
Reusable YouTube Data API v3 CLI helper for @learnAIwithHappy / AI Bootcamp.
Secrets live strictly outside git repos in:
    ~/.gemini/youtube_client_secret.json
    ~/.gemini/youtube_token.json

Usage:
    python ~/knowledge/scripts/youtube_cli.py auth
    python ~/knowledge/scripts/youtube_cli.py channel
    python ~/knowledge/scripts/youtube_cli.py list
    python ~/knowledge/scripts/youtube_cli.py upload --file video.mp4 --title "..." --description "..." --privacy unlisted --thumbnail cover.png
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
    "https://www.googleapis.com/auth/youtube.force-ssl",
]

GEMINI_DIR = Path.home() / ".gemini"
CLIENT_SECRET = GEMINI_DIR / "youtube_client_secret.json"
TOKEN_FILE = GEMINI_DIR / "youtube_token.json"


def get_service():
    creds = None
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CLIENT_SECRET.exists():
                raise SystemExit(f"Missing OAuth client secret at: {CLIENT_SECRET}")
            flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRET), SCOPES)
            creds = flow.run_local_server(port=0, prompt="consent")
        TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")
    return build("youtube", "v3", credentials=creds)


def cmd_auth(_args):
    yt = get_service()
    res = yt.channels().list(part="snippet,statistics", mine=True).execute()
    items = res.get("items", [])
    if not items:
        print("Authenticated, but no YouTube channel found on this Google account.")
        return
    ch = items[0]
    sn = ch["snippet"]
    st = ch["statistics"]
    print(f"Connected! Channel: {sn.get('title')} ({sn.get('customUrl', 'no handle')})")
    print(f"Channel ID: {ch['id']} | Videos: {st.get('videoCount', 0)} | Subs: {st.get('subscriberCount', 0)}")


def cmd_list(args):
    yt = get_service()
    ch = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]
    uploads_id = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    res = yt.playlistItems().list(
        part="snippet,status",
        playlistId=uploads_id,
        maxResults=args.limit,
    ).execute()
    items = res.get("items", [])
    if not items:
        print("No videos uploaded yet.")
        return
    for it in items:
        vid = it["snippet"]["resourceId"]["videoId"]
        title = it["snippet"]["title"]
        privacy = it.get("status", {}).get("privacyStatus", "unknown")
        print(f"- [{privacy}] {title} -> https://youtu.be/{vid}")


def cmd_upload(args):
    video_path = Path(args.file)
    if not video_path.is_file():
        raise SystemExit(f"Video file not found: {video_path}")

    yt = get_service()
    body = {
        "snippet": {
            "title": args.title,
            "description": args.description,
            "categoryId": args.category,
        },
        "status": {
            "privacyStatus": args.privacy,
            "selfDeclaredMadeForKids": False,
        },
    }
    if args.tags:
        body["snippet"]["tags"] = [t.strip() for t in args.tags.split(",") if t.strip()]

    media = MediaFileUpload(str(video_path), chunksize=-1, resumable=True)
    req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    print(f"Uploading {video_path.name} ({video_path.stat().st_size / (1024*1024):.2f} MB)...")
    response = None
    while response is None:
        status, response = req.next_chunk()
        if status:
            print(f"  Progress: {int(status.progress() * 100)}%")

    vid = response["id"]
    actual_privacy = response.get("status", {}).get("privacyStatus", args.privacy)
    print(f"UPLOAD COMPLETE!")
    print(f"Video ID: {vid}")
    print(f"URL: https://youtu.be/{vid}")
    print(f"Studio: https://studio.youtube.com/video/{vid}/edit")
    print(f"Privacy: {actual_privacy}")

    if args.thumbnail:
        thumb_path = Path(args.thumbnail)
        if thumb_path.is_file():
            try:
                yt.thumbnails().set(
                    videoId=vid,
                    media_body=MediaFileUpload(str(thumb_path)),
                ).execute()
                print(f"Thumbnail uploaded: {thumb_path.name}")
            except Exception as e:
                print(f"Thumbnail skipped (custom thumbnails require phone-verified channel): {e}")


def main():
    parser = argparse.ArgumentParser(description="YouTube Data API v3 CLI Helper")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("auth", help="Authenticate via browser OAuth and verify channel")
    sub.add_parser("channel", help="Show connected channel info")

    p_list = sub.add_parser("list", help="List uploaded videos")
    p_list.add_argument("--limit", type=int, default=15)

    p_up = sub.add_parser("upload", help="Upload a video to YouTube")
    p_up.add_argument("--file", required=True)
    p_up.add_argument("--title", required=True)
    p_up.add_argument("--description", default="")
    p_up.add_argument("--privacy", choices=["private", "unlisted", "public"], default="unlisted")
    p_up.add_argument("--category", default="27", help="27=Education, 28=Science & Tech")
    p_up.add_argument("--tags", default="")
    p_up.add_argument("--thumbnail", default="")

    args = parser.parse_args()
    if args.cmd in ("auth", "channel"):
        cmd_auth(args)
    elif args.cmd == "list":
        cmd_list(args)
    elif args.cmd == "upload":
        cmd_upload(args)


if __name__ == "__main__":
    main()
