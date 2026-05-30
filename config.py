from __future__ import annotations

from enum import Enum
from pathlib import Path


class AppState(str, Enum):
    IDLE = "idle"
    LISTENING = "listening"
    THINKING = "thinking"
    EXECUTING = "executing"
    SPEAKING = "speaking"


class ToolName(str, Enum):
    DIRECT_RESPONSE = "direct_response"
    APP_CONTROL = "app_control"
    SYSTEM_MONITOR = "system_monitor"
    FILE_SEARCH = "file_search"
    TERMINAL_EXEC = "terminal_exec"
    GIT_ASSISTANT = "git_assistant"
    SSH_MANAGER = "ssh_manager"
    NOTES = "notes"
    FILE_ANALYZER = "file_analyzer"


APP_NAME = "JARVIS"
OLLAMA_BASE_URL = "http://127.0.0.1:11434"
DEFAULT_MODEL = "llama3.2:3b"

APP_MAP: dict[str, str] = {
    "chrome": "Google Chrome",
    "google chrome": "Google Chrome",
    "brave": "Brave Browser",
    "safari": "Safari",
    "firefox": "Firefox",
    "vscode": "Visual Studio Code",
    "vs code": "Visual Studio Code",
    "code": "Visual Studio Code",
    "cursor": "Cursor",
    "slack": "Slack",
    "terminal": "Terminal",
    "iterm": "iTerm",
    "iterm2": "iTerm",
    "finder": "Finder",
    "notes": "Notes",
    "mail": "Mail",
    "calendar": "Calendar",
    "messages": "Messages",
    "spotify": "Spotify",
    "discord": "Discord",
    "zoom": "zoom.us",
    "xcode": "Xcode",
    "activity monitor": "Activity Monitor",
    "system settings": "System Settings",
    "system preferences": "System Preferences",
}

HOME_DIR = Path.home()
APP_HOME = HOME_DIR / ".jarvis"
LOG_DIR = APP_HOME / "logs"
DB_PATH = APP_HOME / "jarvis.db"
PLUGIN_DIR = APP_HOME / "plugins"

DANGEROUS_COMMANDS = [
    "rm -rf",
    "sudo rm",
    "mkfs",
    "dd if=",
    ":(){:|:&};:",
    "chmod 777 /",
]

MAX_CONTEXT_MESSAGES = 20
SESSION_GAP_SECONDS = 300
WORKFLOW_MIN_MATCHES = 3
WORKFLOW_JACCARD_BYPASS = 0.75
WORKFLOW_JACCARD_TRIGGER = 0.60
