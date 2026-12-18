#!/usr/bin/env python3
"""
Reusable Google Cloud Text-to-Speech (Chirp 3: HD) CLI for @learnAIwithHappy.
Authenticates cleanly via OAuth using ~/.gemini/youtube_client_secret.json (project yt-manager / 25285982070)
and caches its token in ~/.gemini/tts_token.json (because Google Cloud blocks plain API keys on Chirp 3 HD).

Free Tier: 1,000,000 characters/month FREE on Chirp 3: HD voices!

Usage:
    python ~/knowledge/scripts/tts_cli.py voices
    python ~/knowledge/scripts/tts_cli.py speak --text "Hello world!" --out test.mp3
    python ~/knowledge/scripts/tts_cli.py speak --text "Hello!" --voice en-US-Chirp3-HD-Puck --out puck.mp3
"""

from __future__ import annotations

import argparse
import base64
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

GEMINI_DIR = Path.home() / ".gemini"
CLIENT_SECRET = GEMINI_DIR / "youtube_client_secret.json"
TOKEN_FILE = GEMINI_DIR / "tts_token.json"
PROJECT_ID = "25285982070"
SCOPES = ["https://www.googleapis.com/auth/cloud-platform"]
DEFAULT_VOICE = "en-US-Chirp3-HD-Charon"


def get_access_token() -> str:
    creds = None
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except RefreshError:
                TOKEN_FILE.unlink(missing_ok=True)
                creds = None
        else:
            creds = None
        if not creds or not creds.valid:
            if not CLIENT_SECRET.exists():
                raise SystemExit(f"Missing OAuth client secret at: {CLIENT_SECRET}")
            flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRET), SCOPES)
            creds = flow.run_local_server(port=0, prompt="consent", timeout_seconds=300)
        TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")
    return creds.token


def api_request(url: str, payload: dict | None = None) -> dict:
    token = get_access_token()
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Authorization": f"Bearer {token}",
        "X-Goog-User-Project": PROJECT_ID,
    }
    if data:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(
        url,
        data=data,
        headers=headers,
        method="POST" if data else "GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="ignore")
        raise SystemExit(f"Google Cloud TTS API Error ({e.code}):\n{err_body}")


def cmd_voices(_args):
    url = "https://texttospeech.googleapis.com/v1/voices?languageCode=en-US"
    res = api_request(url)
    voices = [v for v in res.get("voices", []) if "Chirp3-HD" in v["name"]]
    print(f"Found {len(voices)} en-US Chirp 3: HD voices:")
    for v in voices:
        print(f"  - {v['name']} ({v.get('ssmlGender', '')})")


def synthesize_to_mp3(
    text: str,
    out_path: str | Path,
    voice: str = DEFAULT_VOICE,
    rate: float = 1.02,
) -> Path:
    """Synthesize speech to an MP3 file using Google Cloud TTS (Chirp 3: HD)."""
    url = "https://texttospeech.googleapis.com/v1/text:synthesize"
    payload = {
        "input": {"text": text},
        "voice": {
            "languageCode": "en-US",
            "name": voice,
        },
        "audioConfig": {
            "audioEncoding": "MP3",
            "speakingRate": rate,
        },
    }
    res = api_request(url, payload)
    audio_bytes = base64.b64decode(res["audioContent"])
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(audio_bytes)
    return out


def cmd_speak(args):
    text = Path(args.file).read_text(encoding="utf-8") if args.file else args.text
    if not text:
        raise SystemExit("Provide --text or --file.")
    out_path = synthesize_to_mp3(text, args.out, voice=args.voice, rate=args.rate)
    print(f"SUCCESS: {out_path} ({out_path.stat().st_size / 1024:.1f} KB, voice={args.voice})")


def cmd_auth(_args):
    cmd_voices(_args)
    print("TTS OAuth token refreshed & verified at ~/.gemini/tts_token.json")


def main():
    sys.stdout.reconfigure(line_buffering=True)
    parser = argparse.ArgumentParser(description="Google Cloud TTS (Chirp 3: HD) CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("auth", help="Force/verify interactive OAuth login for Google Cloud TTS")
    sub.add_parser("voices", help="List available en-US Chirp 3: HD voices")

    p_sp = sub.add_parser("speak", help="Synthesize speech to MP3")
    p_sp.add_argument("--text", default="")
    p_sp.add_argument("--file", default="")
    p_sp.add_argument("--voice", default=DEFAULT_VOICE)
    p_sp.add_argument("--rate", type=float, default=1.02)
    p_sp.add_argument("--out", required=True)

    args = parser.parse_args()
    if args.cmd == "auth":
        cmd_auth(args)
    elif args.cmd == "voices":
        cmd_voices(args)
    elif args.cmd == "speak":
        cmd_speak(args)


if __name__ == "__main__":
    main()
