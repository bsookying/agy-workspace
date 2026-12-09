---
type: "Toolchain Guide"
title: "Android Debug Bridge (ADB) MCP Server"
description: "Architecture, tool capabilities, and client configuration for controlling Android devices through the Model Context Protocol."
resource: "scripts/setup_mcp.sh"
tags: [mcp, adb, android, testing, automation]
status: "stable"
generated:
  by: "antigravity"
  at: "2026-10-11T17:00:00Z"
---

# Android Debug Bridge (ADB) MCP Server

The **`mcp-adb`** server allows AI agents (in Antigravity, Cursor, or Claude Desktop) to directly inspect, control, and take screenshots of the running Android emulator using the Model Context Protocol.

## Capabilities & Tool Catalog

Once connected, `mcp-adb` exposes over 50 native actions:
- **Visual Inspection**: `screenshot_to_file`, `screenshot`, `capture_screen_for_comparison`.
- **UI Tree Exploration**: `get_ui_hierarchy`, `get_clickable_elements`, `find_element_by_text`, `find_element_by_id`.
- **Touch & Gesture Automation**: `tap`, `tap_element`, `swipe`, `scroll_down`, `scroll_up`, `scroll_to_text`.
- **Text & Keyboard Input**: `input_text`, `clear_text_field`, `press_key`, `press_back`, `press_home`.
- **Diagnostics & Telemetry**: `get_logcat`, `get_flutter_logs`, `get_crash_logs`, `get_memory_info`, `get_cpu_info`.

## Installation & Environment Provisioning

Run the turnkey setup script:

```bash
./scripts/setup_mcp.sh
```

### Script Execution Logic
1. **Isolated Virtualenv**: Creates an isolated Python virtual environment at `~/.gemini/mcp-venvs/adb`.
2. **Pinned Dependency**: Installs `r-adb-mcp-server` alongside `mcp<2` (ensuring compatibility with standard Pydantic 2.x JSON schemas).
3. **Agent Registration**: Injects the server configuration into `~/.gemini/config/mcp_config.json`:

```json
{
  "mcpServers": {
    "mcp-adb": {
      "command": "/Users/<user>/.gemini/mcp-venvs/adb/bin/r-adb-mcp-server",
      "args": [],
      "env": {
        "ANDROID_HOME": "/Users/<user>/Library/Android/sdk",
        "PATH": "/Users/<user>/Library/Android/sdk/platform-tools:/Users/<user>/Library/Android/sdk/emulator:/usr/local/bin:/usr/bin:/bin:/opt/homebrew/bin"
      }
    }
  }
}
```

## Cursor IDE Configuration

If using Cursor IDE with native MCP support, add the following entry to your Cursor Settings (`Cursor Settings -> Features -> MCP -> Add New MCP Server`):

- **Name**: `mcp-adb`
- **Type**: `command`
- **Command**: `~/.gemini/mcp-venvs/adb/bin/r-adb-mcp-server`
- **Environment Variables**:
  - `ANDROID_HOME`: `/Users/<your-username>/Library/Android/sdk`
  - `PATH`: `/Users/<your-username>/Library/Android/sdk/platform-tools:/Users/<your-username>/Library/Android/sdk/emulator:/opt/homebrew/bin:/usr/bin:/bin`
