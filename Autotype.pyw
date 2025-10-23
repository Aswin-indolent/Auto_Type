import keyboard
import pyperclip
import time
import threading

# --- CONFIG ---
start_shortcut = "ctrl+alt+`"
pause_key = "num lock"
stop_key = "esc"

char_delay = 0.03  # Faster typing (lower = faster)
# ----------------

paused = threading.Event()
paused.clear()
stop_flag = threading.Event()
stop_flag.clear()

def toggle_pause():
    if paused.is_set():
        paused.clear()
    else:
        paused.set()

def type_clipboard_text():
    text = pyperclip.paste()
    if not text:
        return

    time.sleep(0.3)
    stop_flag.clear()
    paused.clear()

    def type_worker():
        for char in text:
            if stop_flag.is_set():
                break
            while paused.is_set():
                time.sleep(0.05)

            # Use keyboard.write for smoother low-level typing
            keyboard.write(char, delay=0)
            time.sleep(max(char_delay, 0.02))  # Prevent overlap

    t = threading.Thread(target=type_worker, daemon=True)
    t.start()

keyboard.add_hotkey(start_shortcut, type_clipboard_text)
keyboard.add_hotkey(pause_key, toggle_pause)
keyboard.add_hotkey(stop_key, lambda: stop_flag.set())

keyboard.wait(stop_key)