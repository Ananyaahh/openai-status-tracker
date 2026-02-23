# OpenAI Status Tracker

This project monitors the OpenAI status page using its RSS feed.

Design Decisions:
- Uses RSS feed instead of heavy JSON polling.
- RSS is lightweight and scalable across multiple providers.
- Tracks last seen update using local state (last_seen.txt).
- Avoids duplicate alerts.

How to run:
pip install feedparser
python main.py