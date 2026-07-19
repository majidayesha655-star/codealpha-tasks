import os
import re
import shutil
import requests
from datetime import datetime
URL = "https://www.python.org"          
OUTPUT_DIR = "output"
LOG_FILE = os.path.join(OUTPUT_DIR, "titles_log.txt")
BACKUP_FILE = os.path.join(OUTPUT_DIR, "titles_log_backup.txt")

def get_page_title(url: str) -> str:
    """Fetch the page and extract the <title> text using regex."""
    response = requests.get(url, timeout=10)
    response.raise_for_status() 

    match = re.search(r"<title[^>]*>(.*?)</title>", response.text, re.IGNORECASE | re.DOTALL)
    if match:
        return match.group(1).strip()
    return "Title not found"

def ensure_output_dir(path: str) -> None:
    """Create the output folder if it doesn't already exist."""
    if not os.path.exists(path):
        os.makedirs(path)
        print(f"Created folder: {path}")

def backup_existing_log(log_path: str, backup_path: str) -> None:
    """Back up the previous log file before writing new data."""
    if os.path.exists(log_path):
        shutil.copyfile(log_path, backup_path)
        print(f"Backed up existing log to: {backup_path}")

def save_title(title: str, url: str, log_path: str) -> None:
    """Append the scraped title with a timestamp to the log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {url} -> {title}\n")

def main():
    ensure_output_dir(OUTPUT_DIR)
    backup_existing_log(LOG_FILE, BACKUP_FILE)

    print(f"Scraping title from: {URL}")
    title = get_page_title(URL)
    print(f"Found title: {title}")

    save_title(title, URL, LOG_FILE)
    print(f"Saved to: {LOG_FILE}")

if __name__ == "__main__":
    main()