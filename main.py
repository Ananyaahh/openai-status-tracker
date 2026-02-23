import feedparser
import time
import re

URL = "https://status.openai.com/history.rss"

while True:
    feed = feedparser.parse(URL)
    latest_entry = feed.entries[0]
    latest_id = latest_entry.id

    try:
        with open("last_seen.txt", "r") as f:
            last_seen_id = f.read().strip()
    except FileNotFoundError:
        last_seen_id = ""

    if latest_id != last_seen_id:
        print("\nNEW UPDATE DETECTED")
        print("Title:", latest_entry.title)
        print("Published:", latest_entry.published)

        clean_summary = re.sub('<.*?>', '', latest_entry.summary)
        print("Summary:", clean_summary.strip())

        with open("last_seen.txt", "w") as f:
            f.write(latest_id)
    else:
        print("No new updates.")

    time.sleep(60)
