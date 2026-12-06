#!/usr/bin/python3
"""Launch the pinned Mealie MCP server using a GNOME Keyring credential."""

import os
from pathlib import Path
import subprocess
import sys

PACKAGE = "https://github.com/rldiao/mealie-mcp-server/archive/35b629f473268ad02044d12e54962c33808b4e6e.tar.gz"
UVX = str(Path.home() / ".local/bin/uvx")
MEALIE_URL = "http://192.168.88.201:9925"

# MCP clients may omit desktop session variables from child environments.
os.environ.setdefault("XDG_RUNTIME_DIR", f"/run/user/{os.getuid()}")
os.environ.setdefault(
    "DBUS_SESSION_BUS_ADDRESS",
    f"unix:path={os.environ['XDG_RUNTIME_DIR']}/bus",
)

try:
    result = subprocess.run(
        [
            "/usr/bin/secret-tool", "lookup",
            "application", "codex-mealie-mcp",
            "server", MEALIE_URL,
        ],
        capture_output=True,
        text=True,
        timeout=15,
        check=False,
    )
except (OSError, subprocess.TimeoutExpired):
    sys.exit("Unable to access GNOME Keyring. Unlock your login keyring and reconnect Mealie MCP.")
token = result.stdout.strip()
if result.returncode or not token or any(c.isspace() for c in token):
    sys.exit("Mealie API token unavailable in GNOME Keyring. Unlock your login keyring and reconnect Mealie MCP.")
os.environ["MEALIE_API_KEY"] = token
os.environ["MEALIE_BASE_URL"] = MEALIE_URL
os.environ["MCP_TRANSPORT"] = "stdio"
os.execv(UVX, [UVX, "--from", PACKAGE, "mealie-mcp-server"])
