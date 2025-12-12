import pyautogui
import subprocess
import time
import logging
import webbrowser
import requests

# ------------------------------
# Setup logging
# ------------------------------
logging.basicConfig(filename="agent_log.txt", level=logging.INFO,
                    format="%(asctime)s - %(message)s")

# ------------------------------
# Human-like mouse movement & typing
# ------------------------------
def human_click_and_type(x, y, text):
    pyautogui.moveTo(x, y, duration=1.5)  # human-like move
    pyautogui.click()
    pyautogui.write(text, interval=0.1)  # slow typing
    logging.info(f"Mouse clicked at ({x},{y}) and typed '{text}'")

# ------------------------------
# Open browser and navigate
# ------------------------------
def open_browser(url):
    webbrowser.open(url)
    logging.info(f"Opened browser with URL: {url}")
    time.sleep(5)  # wait for browser to load

# ------------------------------
# Check internet connectivity
# ------------------------------
def check_internet(url="https://www.google.com"):
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            logging.info("Internet: Connected")
            return True
    except:
        logging.info("Internet: Not reachable")
    return False

# ------------------------------
# Get system version
# ------------------------------
def get_system_version():
    version = subprocess.getoutput("ver")  # Windows OS version
    logging.info(f"System Version: {version}")
    return version

# ------------------------------
# Get browser info (simulate human browsing)
# ------------------------------
def get_browser_info(url=None):
    if url is None:
        url = "https://www.whatismybrowser.com/"
    human_click_and_type(400, 50, url)
    pyautogui.press('enter')
    logging.info(f"Navigated to {url}")
    time.sleep(7)  # wait for page to load
    logging.info("Browser info page loaded")

# ------------------------------
# Mistral-driven agent task
# ------------------------------
def agent_task(user_instruction):
    logging.info("Agent started executing tasks...")
    
    # ------------------------------
    # Pseudo-integration with Mistral LLM
    # ------------------------------
    # Here Mistral LLM generates steps dynamically based on user_instruction
    # For example purposes, we simulate what Mistral would output
    
    # Example: LLM interprets instruction and generates Python actions
    steps = [
        {"action": "check_internet"},
        {"action": "get_system_version"},
        {"action": "open_browser", "url": "https://www.whatismybrowser.com/"},
        {"action": "get_browser_info", "url": "https://www.whatismybrowser.com/"}
    ]
    
    # Execute each step dynamically
    for step in steps:
        action = step["action"]
        if action == "check_internet":
            connected = check_internet()
            if connected:
                logging.info("Internet is working")
            else:
                logging.info("Internet is not working")
        elif action == "get_system_version":
            version = get_system_version()
            print(f"OS Version: {version}")
        elif action == "open_browser":
            open_browser(step.get("url"))
        elif action == "get_browser_info":
            get_browser_info(step.get("url"))
    
    logging.info("Agent finished all tasks.")


# Run agent

if __name__== "__main__":
    instruction = "Check internet, get OS and browser version, log everything"
    agent_task(instruction)
    print("Task completed! Check 'agent_log.txt' for full log.")