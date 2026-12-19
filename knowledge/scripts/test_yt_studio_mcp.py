#!/usr/bin/env python3
"""Unit and JSON-RPC stdio tests for yt_studio_mcp.py."""

from __future__ import annotations

import json
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import yt_studio_mcp as mcp  # noqa: E402


def _make_png(path: Path, width: int, height: int, pad_bytes: int = 0) -> None:
    """Create a minimal valid PNG with IHDR dimensions and optional padding."""
    ihdr_data = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    ihdr_crc = zlib.crc32(b"IHDR" + ihdr_data) & 0xFFFFFFFF
    ihdr_chunk = struct.pack(">I", len(ihdr_data)) + b"IHDR" + ihdr_data + struct.pack(">I", ihdr_crc)

    iend_chunk = struct.pack(">I", 0) + b"IEND" + struct.pack(">I", zlib.crc32(b"IEND") & 0xFFFFFFFF)
    raw = b"\x89PNG\r\n\x1a\n" + ihdr_chunk + iend_chunk
    if pad_bytes > len(raw):
        raw += b"\x00" * (pad_bytes - len(raw))
    path.write_bytes(raw)


class TestYtStudioMcp(unittest.TestCase):
    def test_jsonrpc_initialize_list_and_call(self):
        with tempfile.TemporaryDirectory() as tmp:
            qpath = str(Path(tmp) / "queue.json")
            requests = [
                json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05"}}),
                json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}),
                json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list"}),
                json.dumps({
                    "jsonrpc": "2.0",
                    "id": 3,
                    "method": "tools/call",
                    "params": {
                        "name": "yt_episode_preflight",
                        "arguments": {
                            "channel": "learnai",
                            "title": "Build a Safe YouTube MCP Server in Python",
                            "description": "Step 1 -> Step 2",
                        },
                    },
                }),
            ]
            env = dict(**{"PATH": "", "YT_STUDIO_QUEUE_PATH": qpath})
            proc = subprocess.run(
                [sys.executable, str(Path(__file__).resolve().parent / "yt_studio_mcp.py")],
                input="\n".join(requests) + "\n",
                text=True,
                capture_output=True,
                check=True,
                env={**__import__("os").environ, **env},
            )
            lines = [json.loads(line) for line in proc.stdout.strip().splitlines() if line.strip()]
            self.assertEqual(len(lines), 3)
            self.assertEqual(lines[0]["result"]["serverInfo"]["name"], "mcp-yt-studio")
            tool_names = [t["name"] for t in lines[1]["result"]["tools"]]
            self.assertEqual(
                tool_names,
                [
                    "yt_series_queue",
                    "yt_episode_preflight",
                    "yt_render_status",
                    "yt_multimodal_qa",
                    "yt_safe_upload",
                    "yt_safe_metadata",
                ],
            )
            call_payload = json.loads(lines[2]["result"]["content"][0]["text"])
            self.assertTrue(call_payload["ok"])
            self.assertEqual(call_payload["sanitized_description"], "Step 1 → Step 2")

    def test_series_queue_crud(self):
        with tempfile.TemporaryDirectory() as tmp:
            qpath = str(Path(tmp) / "queue.json")
            added = mcp.tool_series_queue(
                action="add",
                channel="learnai",
                series="AI Engineering",
                title="Stop Letting AI Edit Code First",
                stage="idea",
                queue_path=qpath,
            )
            ep_id = added["episode"]["id"]
            listed = mcp.tool_series_queue(action="list", channel="learnai", queue_path=qpath)
            self.assertEqual(listed["count"], 1)

            updated = mcp.tool_series_queue(
                action="update",
                item_id=ep_id,
                stage="script_locked",
                notes="Hook approved",
                queue_path=qpath,
            )
            self.assertEqual(updated["episode"]["stage"], "script_locked")
            self.assertEqual(updated["episode"]["notes"], "Hook approved")

            deleted = mcp.tool_series_queue(action="delete", item_id=ep_id, queue_path=qpath)
            self.assertEqual(deleted["deleted_id"], ep_id)
            self.assertEqual(mcp.tool_series_queue(action="list", channel="all", queue_path=qpath)["count"], 0)

    def test_preflight_validation_rules(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            good_thumb = tmp_dir / "thumb_good.png"
            _make_png(good_thumb, 1920, 1080)

            big_thumb = tmp_dir / "thumb_big.png"
            _make_png(big_thumb, 1280, 720, pad_bytes=(2 * 1024 * 1024 + 512))

            square_thumb = tmp_dir / "thumb_square.png"
            _make_png(square_thumb, 800, 800)

            render_py = tmp_dir / "render_ep.py"
            render_py.write_text("# uses zoompan\nxfade = 'zoompan=z=1.06'\n", encoding="utf-8")

            mp4 = tmp_dir / "master.mp4"
            mp4.write_bytes(b"\x00\x00\x00\x20ftypisom")

            # 1. Clean pass with arrow sanitization
            res_ok = mcp.tool_episode_preflight(
                channel="learnai",
                title="Fix AI Memory Forever with 3 Markdown Files",
                description="Step 1 -> Step 2",
                thumbnail_path=str(good_thumb),
                video_path=str(mp4),
                duration_seconds=540,
            )
            self.assertTrue(res_ok["ok"])
            self.assertEqual(res_ok["sanitized_description"], "Step 1 → Step 2")
            self.assertEqual(res_ok["details"]["thumbnail"]["width"], 1920)

            # 2. Raw <> angle bracket error + Part 1 warning + YPP duration warning
            res_bad = mcp.tool_episode_preflight(
                channel="learnai",
                title="Part 1: Extremely Long Title That Definitely Exceeds Sixty Characters Easily",
                description="Use <script> tag",
                duration_seconds=200,
                is_short=False,
                script_text="Open YAML in ~/knowledge — AI will read it",
                render_script_path=str(render_py),
                thumbnail_path=str(square_thumb),
            )
            self.assertFalse(res_bad["ok"])
            self.assertTrue(any("<" in e for e in res_bad["errors"]))
            self.assertTrue(any("60 chars" in w for w in res_bad["warnings"]))
            self.assertTrue(any("Part 1" in w for w in res_bad["warnings"]))
            self.assertTrue(any("510s" in w for w in res_bad["warnings"]))
            self.assertTrue(any("YAML" in w for w in res_bad["warnings"]))
            self.assertTrue(any("~/" in w for w in res_bad["warnings"]))
            self.assertTrue(any("em-dash" in w for w in res_bad["warnings"]))
            self.assertTrue(any("zoompan" in w for w in res_bad["warnings"]))
            self.assertTrue(any("1280x720" in w for w in res_bad["warnings"]))
            self.assertTrue(any("16:9" in w for w in res_bad["warnings"]))

            # 3. Short video skips YPP 510s warning; >2MB thumb fails
            res_short = mcp.tool_episode_preflight(
                channel="learnai",
                title="Quick Tip",
                description="Clean",
                duration_seconds=45,
                is_short=True,
                thumbnail_path=str(big_thumb),
            )
            self.assertFalse(res_short["ok"])
            self.assertFalse(any("510s" in w for w in res_short["warnings"]))
            self.assertTrue(any("2 MB" in e for e in res_short["errors"]))

            # 4. Beer-IQ BJCP trademark ban + OPSEC leak check
            res_tm = mcp.tool_episode_preflight(
                channel="beeriq",
                title="BJCP Scoresheet Guide by bsookying",
                description="Path C:\\Users\\benso\\secret and key AIzaSyD1234567890123456789012",
            )
            self.assertFalse(res_tm["ok"])
            self.assertTrue(any("BJCP" in e for e in res_tm["errors"]))
            self.assertTrue(any("personal_github_handle" in e for e in res_tm["errors"]))
            self.assertTrue(any("windows_user_path" in e for e in res_tm["errors"]))
            self.assertTrue(any("google_api_key" in e for e in res_tm["errors"]))

    def test_render_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "audio").mkdir()
            (root / "audio" / "s01.wav").write_bytes(b"RIFFdata")
            (root / "output").mkdir()
            (root / "output" / "ep_v1.mp4").write_bytes(b"0" * 1024)
            _make_png(root / "thumb_hook.png", 1280, 720)
            (root / "manifest.json").write_text("{}", encoding="utf-8")

            status = mcp.tool_render_status(str(root))
            self.assertEqual(status["audio_count"], 1)
            self.assertEqual(status["mp4_count"], 1)
            self.assertEqual(status["thumbnail_count"], 1)
            self.assertEqual(status["thumbnails"][0]["width"], 1280)
            self.assertIn("manifest.json", status["scripts_and_manifests"])

    def test_safe_upload_and_metadata_gates(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            mp4 = tmp_dir / "ep.mp4"
            mp4.write_bytes(b"mp4bytes")
            cli = tmp_dir / "aistudio_cli.py"
            cli.write_text("# mock cli\n", encoding="utf-8")

            # Multimodal QA dry run
            qa = mcp.tool_multimodal_qa(str(mp4), dry_run=True, aistudio_cli_path=str(cli))
            self.assertEqual(qa["status"], "dry_run")
            self.assertIn("chapters", qa["command"])

            # Dry run safe upload defaults to unlisted
            dry_up = mcp.tool_safe_upload(
                video_path=str(mp4),
                title="Safe MCP Demo",
                description="Flow A -> B",
                confirm_live=False,
            )
            self.assertEqual(dry_up["status"], "dry_run")
            self.assertEqual(dry_up["payload"]["status"]["privacyStatus"], "unlisted")
            self.assertEqual(dry_up["payload"]["snippet"]["description"], "Flow A → B")

            # Blocked by preflight when raw < is present
            blocked = mcp.tool_safe_upload(
                video_path=str(mp4),
                title="Safe MCP Demo",
                description="Bad <tag>",
                confirm_live=True,
            )
            self.assertEqual(blocked["status"], "blocked_by_preflight")

            # Hard channel lock abort on wrong channel ID (personal channel)
            mock_yt = MagicMock()
            mock_yt.channels.return_value.list.return_value.execute.return_value = {
                "items": [{"id": "UC_gtuQokSMEbLftTsFqXPFw", "snippet": {"title": "Personal"}}]
            }
            with patch.object(mcp, "_get_youtube_service", return_value=mock_yt):
                with self.assertRaises(RuntimeError) as ctx:
                    mcp.tool_safe_metadata(
                        video_id="abc123",
                        title="Updated Safe Title",
                        description="Clean",
                        channel="learnai",
                        confirm_live=True,
                    )
                self.assertIn("CHANNEL LOCK ABORT", str(ctx.exception))

    def test_eleven_v4_preflight_rules(self):
        res_bad = mcp.tool_episode_preflight(
            channel="learnai",
            title="Clean Title For Eleven V4 Check",
            description="Clean description",
            eleven_v4_text='Wait <break time="1.0s" /> [standing] let us check bsookying.',
        )
        self.assertFalse(res_bad["ok"])
        self.assertTrue(any("SSML" in e for e in res_bad["errors"]))
        self.assertTrue(any("non-auditory" in e for e in res_bad["errors"]))
        self.assertTrue(any("personal_github_handle" in e for e in res_bad["errors"]))

        res_ok = mcp.tool_episode_preflight(
            channel="learnai",
            title="Clean Title For Eleven V4 Check",
            description="Clean description",
            eleven_v4_text='[deadpan] Stop repeating commands... try "/ˌbaɪoʊˈkemɪstri/" cleanly.',
        )
        self.assertTrue(res_ok["ok"])
        self.assertEqual(res_ok["errors"], [])


if __name__ == "__main__":
    unittest.main()
