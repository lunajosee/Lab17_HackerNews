"""Program Name: Lab 17 - Hacker News Comment Counts
Author: Jose Luna
Purpose: Retrieve top Hacker News articles and handle missing comment counts.
Starter Code: hn_submissions.py from Python Crash Course by Eric Matthes.
Source: https://github.com/ehmatthes/pcc_3e/blob/main/chapter_17/hn_submissions.py
Date: December 17, 2026
"""

from operator import itemgetter

import requests


# Request the current list of top submission IDs.
url = "https://hacker-news.firebaseio.com/v0/topstories.json"
response = requests.get(url, timeout=15)
print(f"Status code: {response.status_code}")
response.raise_for_status()

submission_ids = response.json()
submission_dicts = []

# Retrieve details for the first 30 submissions.
for submission_id in submission_ids[:30]:
    url = (
        "https://hacker-news.firebaseio.com/v0/"
        f"item/{submission_id}.json"
    )
    response = requests.get(url, timeout=15)
    print(f"id: {submission_id}\tstatus: {response.status_code}")
    response.raise_for_status()
    response_dict = response.json()

    # Skip unavailable submissions.
    if not isinstance(response_dict, dict):
        continue

    submission_dict = {
        "title": response_dict.get("title", "Untitled submission"),
        "hn_link": f"https://news.ycombinator.com/item?id={submission_id}",
        # Missing comment counts default to zero.
        "comments": response_dict.get("descendants", 0),
    }
    submission_dicts.append(submission_dict)

# Show the submissions with the most comments first.
submission_dicts = sorted(
    submission_dicts,
    key=itemgetter("comments"),
    reverse=True,
)

for submission in submission_dicts:
    print(f"\nTitle: {submission['title']}")
    print(f"Discussion link: {submission['hn_link']}")
    print(f"Comments: {submission['comments']}")