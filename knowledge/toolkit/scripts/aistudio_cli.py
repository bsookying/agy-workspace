#!/usr/bin/env python3
"""
Reusable Google AI Studio (Gemini API) CLI helper for @learnAIwithHappy.
Reads GEMINI_API_KEY strictly from environment or ~/.gemini/aistudio.env (never committed to Git).

Usage:
    python ~/knowledge/scripts/aistudio_cli.py test
    python ~/knowledge/scripts/aistudio_cli.py ask --prompt "Summarize MCP in 3 bullets"
    python ~/knowledge/scripts/aistudio_cli.py chapters --file episode.mp4
"""

from __future__ import annotations

import argparse
import os
import time
from pathlib import Path

from google import genai

ENV_FILE = Path.home() / ".gemini" / "aistudio.env"
DEFAULT_MODEL = "gemini-3.8-flash"


def load_api_key() -> str:
    if os.environ.get("GEMINI_API_KEY"):
        return os.environ["GEMINI_API_KEY"].strip()
    if ENV_FILE.is_file():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("GEMINI_API_KEY="):
                val = line.split("=", 1)[1].strip().strip('"').strip("'")
                if val:
                    return val
    raise SystemExit(
        f"Missing GEMINI_API_KEY.\n"
        f"1. Grab a free key at https://aistudio.google.com/apikey\n"
        f"2. Save it in {ENV_FILE} as:\n"
        f"   GEMINI_API_KEY=your_key_here"
    )


def get_client() -> genai.Client:
    return genai.Client(api_key=load_api_key())


def cmd_test(args):
    client = get_client()
    resp = client.models.generate_content(
        model=args.model,
        contents="Reply with exactly: GOOGLE AI STUDIO CONNECTED",
    )
    print(f"Model: {args.model}")
    print(f"Response: {resp.text.strip()}")


def upload_and_wait(client: genai.Client, file_path: Path):
    print(f"Uploading {file_path.name} ({file_path.stat().st_size / (1024*1024):.2f} MB) to Gemini Files API...")
    uploaded = client.files.upload(file=str(file_path))
    while uploaded.state.name == "PROCESSING":
        print("  Processing media...")
        time.sleep(3)
        uploaded = client.files.get(name=uploaded.name)
    if uploaded.state.name != "ACTIVE":
        raise SystemExit(f"File processing failed: {uploaded.state.name}")
    return uploaded


def cmd_ask(args):
    client = get_client()
    contents = []
    uploaded = None
    if args.file:
        p = Path(args.file)
        if not p.is_file():
            raise SystemExit(f"File not found: {p}")
        uploaded = upload_and_wait(client, p)
        contents.append(uploaded)
    contents.append(args.prompt)

    resp = client.models.generate_content(model=args.model, contents=contents)
    print(resp.text)
    if uploaded:
        try:
            client.files.delete(name=uploaded.name)
        except Exception:
            pass


def cmd_chapters(args):
    p = Path(args.file)
    if not p.is_file():
        raise SystemExit(f"Video file not found: {p}")
    client = get_client()
    uploaded = upload_and_wait(client, p)
    prompt = (
        "Watch and listen to this YouTube video carefully and output:\n"
        "1. Exact YouTube Chapters (starting at 00:00) ready to paste into a YouTube description.\n"
        "2. Top 3 self-contained 25-45 second Shorts clip timestamps with a catchy hook title for each.\n"
        "3. Brief QA notes: any visual clipping, awkward silence, or audio pacing issues spotted."
    )
    resp = client.models.generate_content(model=args.model, contents=[uploaded, prompt])
    print(resp.text)
    try:
        client.files.delete(name=uploaded.name)
    except Exception:
        pass


def main():
    parser = argparse.ArgumentParser(description="Google AI Studio (Gemini API) CLI Helper")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("test", help="Verify GEMINI_API_KEY connectivity")

    p_ask = sub.add_parser("ask", help="Query Gemini with optional file (PDF, image, audio, video)")
    p_ask.add_argument("--prompt", required=True)
    p_ask.add_argument("--file", default="")

    p_ch = sub.add_parser("chapters", help="Generate YouTube chapters, Shorts timestamps & QA notes from an MP4")
    p_ch.add_argument("--file", required=True)

    args = parser.parse_args()
    if args.cmd == "test":
        cmd_test(args)
    elif args.cmd == "ask":
        cmd_ask(args)
    elif args.cmd == "chapters":
        cmd_chapters(args)


if __name__ == "__main__":
    main()
