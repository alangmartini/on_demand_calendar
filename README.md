# On-Demand Calendar

A hotkey-triggered Google Calendar assistant that uses Claude Code with MCP.

## Setup

1. Install dependencies:
   ```bash
   make install
   ```

2. Make sure Claude Code CLI is installed and has the Google Calendar MCP server configured.

## Usage

1. Run the app:
   ```bash
   make start
   ```

2. Press **Ctrl+Shift+C** to open the input dialog.

3. Type your request in natural language:

   **Create events:**
   - "Meeting with John tomorrow at 2pm"
   - "Lunch with Sarah on Friday at noon for 1 hour"
   - "Team standup every weekday at 9am"

   **Check existing appointments:**
   - "Do I have an appointment at 3pm today?"
   - "Did I already note the dentist appointment on Monday?"
   - "What meetings do I have tomorrow?"

4. Press **Ctrl+Enter** to submit, or **Esc** to cancel.

## How It Works

The app listens for global hotkeys using `pynput`. When triggered, it shows a popup dialog for calendar requests. The input is then passed to Claude Code CLI, which uses the Google Calendar MCP tools to either create events or search for existing appointments based on the request.

## Requirements

- Python 3.8+
- Claude Code CLI with Google Calendar MCP configured
- X11 display (for the GUI popup on Linux)
