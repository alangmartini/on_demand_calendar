#!/usr/bin/env python3
"""
Hotkey-triggered Google Calendar event creator.

Listens for a global hotkey and prompts for event details,
then invokes Claude Code to create the calendar event via MCP.
"""

import subprocess
import threading
import tkinter as tk
from tkinter import ttk
from pynput import keyboard
import sys
import os

# Default hotkey: Ctrl+Shift+C
HOTKEY_COMBO = {keyboard.Key.ctrl, keyboard.Key.shift}
HOTKEY_CHAR = 'c'

# Track currently pressed keys
current_keys = set()


def create_calendar_event(event_description: str) -> None:
    """Invoke Claude Code to create a calendar event."""
    prompt = f"""Create a Google Calendar event with the following details:

{event_description}

Use the MCP Google Calendar tools to:
1. First get the current time to understand today's date
2. Then create the event on my primary calendar

Be concise in your response - just confirm the event was created with its details."""

    print(f"\n🗓️  Creating calendar event...")
    print(f"   Description: {event_description}")
    print("-" * 50)

    try:
        # Run claude CLI with the prompt
        result = subprocess.run(
            ["claude", "--print", "-p", prompt],
            capture_output=False,
            text=True,
        )
        print("-" * 50)
        if result.returncode == 0:
            print("✅ Event creation completed!")
        else:
            print(f"⚠️  Claude exited with code {result.returncode}")
    except FileNotFoundError:
        print("❌ Error: 'claude' command not found. Make sure Claude Code CLI is installed.")
    except Exception as e:
        print(f"❌ Error: {e}")


def show_input_dialog() -> None:
    """Show a popup dialog to get event details from user."""
    root = tk.Tk()
    root.title("📅 Quick Calendar Event")

    # Make window appear on top
    root.attributes('-topmost', True)
    root.lift()
    root.focus_force()

    # Center the window
    window_width = 500
    window_height = 200
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2
    root.geometry(f"{window_width}x{window_height}+{x}+{y}")

    # Style
    root.configure(bg='#2b2b2b')
    style = ttk.Style()
    style.theme_use('clam')

    # Main frame
    frame = tk.Frame(root, bg='#2b2b2b', padx=20, pady=20)
    frame.pack(fill=tk.BOTH, expand=True)

    # Label
    label = tk.Label(
        frame,
        text="Enter event details (natural language):",
        bg='#2b2b2b',
        fg='white',
        font=('Helvetica', 12)
    )
    label.pack(anchor='w', pady=(0, 10))

    # Text entry
    entry = tk.Text(
        frame,
        height=4,
        font=('Helvetica', 11),
        bg='#3c3c3c',
        fg='white',
        insertbackground='white',
        relief='flat',
        padx=10,
        pady=10
    )
    entry.pack(fill=tk.X, pady=(0, 15))
    entry.focus_set()

    # Hint label
    hint = tk.Label(
        frame,
        text="Example: Meeting with John tomorrow at 2pm for 1 hour",
        bg='#2b2b2b',
        fg='#888888',
        font=('Helvetica', 9)
    )
    hint.pack(anchor='w')

    def submit(event=None):
        text = entry.get("1.0", tk.END).strip()
        root.destroy()
        if text:
            # Run in separate thread to not block
            thread = threading.Thread(target=create_calendar_event, args=(text,))
            thread.start()

    def cancel(event=None):
        root.destroy()
        print("❌ Cancelled")

    # Button frame
    btn_frame = tk.Frame(frame, bg='#2b2b2b')
    btn_frame.pack(fill=tk.X, pady=(10, 0))

    cancel_btn = tk.Button(
        btn_frame,
        text="Cancel (Esc)",
        command=cancel,
        bg='#4a4a4a',
        fg='white',
        relief='flat',
        padx=15,
        pady=5
    )
    cancel_btn.pack(side=tk.RIGHT, padx=(10, 0))

    submit_btn = tk.Button(
        btn_frame,
        text="Create Event (Ctrl+Enter)",
        command=submit,
        bg='#0066cc',
        fg='white',
        relief='flat',
        padx=15,
        pady=5
    )
    submit_btn.pack(side=tk.RIGHT)

    # Keybindings
    root.bind('<Escape>', cancel)
    root.bind('<Control-Return>', submit)

    root.mainloop()


def on_press(key):
    """Handle key press events."""
    # Add modifier keys to current set
    if key in HOTKEY_COMBO:
        current_keys.add(key)

    # Check if hotkey combo + character is pressed
    try:
        if hasattr(key, 'char') and key.char == HOTKEY_CHAR:
            if HOTKEY_COMBO.issubset(current_keys):
                print("\n🔔 Hotkey triggered! Opening input dialog...")
                # Run dialog in main thread via threading
                dialog_thread = threading.Thread(target=show_input_dialog)
                dialog_thread.start()
    except AttributeError:
        pass


def on_release(key):
    """Handle key release events."""
    if key in current_keys:
        current_keys.discard(key)


def main():
    """Main entry point."""
    print("=" * 50)
    print("📅 Calendar Hotkey App")
    print("=" * 50)
    print(f"Hotkey: Ctrl+Shift+C")
    print("Press the hotkey to create a calendar event")
    print("Press Ctrl+C to exit")
    print("=" * 50)

    # Start the keyboard listener
    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        try:
            listener.join()
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            sys.exit(0)


if __name__ == "__main__":
    main()
