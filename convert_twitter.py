import json
import csv

INPUT_FILES = [
    r"twitter - non halal.ndjson",
]

output_file = "twitter_non_halal.csv"

with open(output_file, 'w', newline='', encoding='utf-8') as outfile:
    writer = csv.writer(outfile)

    # header
    writer.writerow([
        "tweet_id",
        "created_at",
        "text",
        "username",
        "name",
        "location",
        "retweet_count",
        "favorite_count",
        "view_count",
        "reply_count"
    ])

    for input_file in INPUT_FILES:
        with open(input_file, 'r', encoding='utf-8') as infile:

            for line in infile:
                try:
                    obj = json.loads(line)

                    data = obj.get("data", {})
                    legacy = data.get("legacy", {})

                    user = data.get("core", {}) \
                               .get("user_results", {}) \
                               .get("result", {})

                    tweet_id = legacy.get("id_str")
                    created_at = legacy.get("created_at")
                    text = legacy.get("full_text", "").replace("\n", " ")

                    username = user.get("core", {}).get("screen_name")
                    name = user.get("core", {}).get("name")

                    location = user.get("location", {}).get("location")

                    retweet_count = legacy.get("retweet_count")
                    favorite_count = legacy.get("favorite_count")
                    reply_count = legacy.get("reply_count") 

                    view_count = data.get("views", {}).get("count")

                    writer.writerow([
                        tweet_id,
                        created_at,
                        text,
                        username,
                        name,
                        location,
                        retweet_count,
                        favorite_count,
                        view_count,
                        reply_count
                    ])

                except json.JSONDecodeError:
                    continue

print("Selesai convert NDJSON → CSV")