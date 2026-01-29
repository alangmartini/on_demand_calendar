# On-Demand Calendar

A hotkey-triggered Google Calendar event creator that uses Claude Code with MCP.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Make sure Claude Code CLI is installed and has the Google Calendar MCP server configured.

## Usage

1. Run the app:
   ```bash
   python calendar_hotkey.py
   ```

2. Press **Ctrl+Shift+C** to open the input dialog.

3. Type your event in natural language:
   - "Meeting with John tomorrow at 2pm"
   - "Lunch with Sarah on Friday at noon for 1 hour"
   - "Team standup every weekday at 9am"

4. Press **Ctrl+Enter** to create the event, or **Esc** to cancel.

## How It Works

The app listens for global hotkeys using `pynput`. When triggered, it shows a popup dialog for event input. The input is then passed to Claude Code CLI, which uses the Google Calendar MCP tools to create the actual calendar event.

## Requirements

- Python 3.8+
- Claude Code CLI with Google Calendar MCP configured
- X11 display (for the GUI popup on Linux)
