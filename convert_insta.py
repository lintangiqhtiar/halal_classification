import json
import csv
from datetime import datetime

input_file = "insta - non halal.ndjson"
output_file = "insta-non_halal.csv"

with open(input_file, "r", encoding="utf-8") as infile, \
     open(output_file, "w", newline="", encoding="utf-8") as outfile:

    fieldnames = [
        "post_id",
        "shortcode",
        "date",
        "username",
        "caption",
        "likes",
        "comments",
        "location_name",
        "url"
    ]

    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    for line in infile:
        obj = json.loads(line)

        data = obj.get("data", {})

        caption = ""
        if data.get("caption"):
            caption = data["caption"].get("text")

        timestamp = data.get("taken_at")
        date = None
        if timestamp:
            date = datetime.fromtimestamp(timestamp)

        location_name = None
        if data.get("location"):
            location_name = data["location"].get("name")

        shortcode = data.get("code")

        writer.writerow({
            "post_id": data.get("id"),
            "shortcode": shortcode,
            "date": date,
            "username": data.get("user", {}).get("username"),
            "caption": caption,
            "likes": data.get("like_count"),
            "comments": data.get("comment_count"),
            "location_name": location_name,
            "url": f"https://www.instagram.com/p/{shortcode}/" if shortcode else None
        })

print("Selesai convert NDJSON → CSV")