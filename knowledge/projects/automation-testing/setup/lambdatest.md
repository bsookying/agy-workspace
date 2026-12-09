---
type: "Toolchain Guide"
title: "LambdaTest Real-Device Cloud Automation"
description: "Cloud mobile testing infrastructure and MCP server configuration for running test suites against real physical devices."
tags: [cloud, lambdatest, real-devices, testing, mcp]
status: "stable"
generated:
  by: "antigravity"
  at: "2026-10-11T17:00:00Z"
---

# LambdaTest Real-Device Cloud Automation

For cross-device verification beyond the local Pixel 8 AVD, Beer Judge Mobile leverages **LambdaTest** for cloud automation across real Android and iOS devices.

## Capabilities

With the `mcp-lambdatest` integration, agents can:
1. **App Uploads**: Upload fresh `.apk` or `.aab` builds via `upload_app` or `uploadAppVirtualDevice`.
2. **Device Matrix Discovery**: Enumerate supported platforms and real devices via `listDevicesForTesting` and `getSupportedPlatforms`.
3. **Automated Test Execution**: Trigger HyperExecute or Appium test sessions via `triggerSuiteRun`.
4. **Visual & Network Telemetry**: Retrieve live screenshots (`getSessionScreenshots`), full video recordings (`getSessionVideo`), and device network logs (`getAutomationTestNetworkLogs`).

## Configuration

In `~/.gemini/config/mcp_config.json`:

```json
{
  "mcpServers": {
    "mcp-lambdatest": {
      "command": "npx",
      "args": ["-y", "@lambdatest/mcp-server"],
      "env": {
        "LT_USERNAME": "your_lambdatest_username",
        "LT_ACCESS_KEY": "your_lambdatest_access_key"
      }
    }
  }
}
```

Ensure `LT_USERNAME` and `LT_ACCESS_KEY` are exported in your shell profile (`~/.zshrc`).
