import json
import csv
from datetime import datetime

input_file = "zeeschuimer-export-tiktok.com-2026-03-27T150302.ndjson"
output_file = "tiktok_kuliner_pacitan.csv"

with open(input_file, "r", encoding="utf-8") as infile, \
     open(output_file, "w", newline="", encoding="utf-8") as outfile:

    fieldnames = [
        "video_id",
        "create_time",
        "username",
        "nickname",
        "description",
        "hashtags",
        "poi_name",
        "poi_city",
        "poi_address",
        "like_count",
        "comment_count",
        "share_count",
        "play_count",
        "kabupaten"
    ]

    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    for line in infile:
        try:
            obj = json.loads(line)

            data = obj.get("data", {})

            # author
            author = data.get("author", {})
            username = author.get("uniqueId")
            #nickname = author.get("nickname")

            # caption
            description = data.get("desc", "").replace("\n", " ")

            # timestamp
            ts = data.get("createTime")
            create_time = None
            if ts:
                create_time = datetime.fromtimestamp(ts)

            # stats
            stats = data.get("stats", {})
            like_count = stats.get("diggCount")
            comment_count = stats.get("commentCount")
            share_count = stats.get("shareCount")
            play_count = stats.get("playCount")

            # hashtags
            hashtags = []
            for h in data.get("challenges", []):
                hashtags.append(h.get("title"))
            hashtags = ",".join(filter(None, hashtags))

            # location / POI
            poi = data.get("poi", {})
            poi_name = poi.get("name")
            poi_city = poi.get("city")
            poi_address = poi.get("address")

            writer.writerow({
                "video_id": data.get("id"),
                "create_time": create_time,
                "username": username,
                #"nickname": nickname,
                "description": description,
                "hashtags": hashtags,
                "poi_name": poi_name,
                "poi_city": poi_city,
                "poi_address": poi_address,
                "like_count": like_count,
                "comment_count": comment_count,
                "share_count": share_count,
                "play_count": play_count,
                "kabupaten": "pacitan" #sesuaikan nama kabupaten
            })

        except json.JSONDecodeError:
            continue

print("Selesai convert NDJSON TikTok → CSV")