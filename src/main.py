import pyautogui
import time

while True:
    # Locate the "Accept" button on the screen
    accept_button = pyautogui.locateOnScreen('../assets/accept_button.png', confidence=0.8)
    
    if accept_button:
        # If found, click the center of the button
        pyautogui.click(pyautogui.center(accept_button))
        print("Accepted the match!")
        # Wait for a while to avoid multiple clicks
        time.sleep(10)
    else:
        print("Accept button not found. Scanning again...")
    
    # Wait before scanning again
    time.sleep(2)
