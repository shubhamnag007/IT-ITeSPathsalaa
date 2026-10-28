import json
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATABASE_PATH = ROOT / "videos.json"
YOUTUBE_NS = {"yt": "http://www.youtube.com/xml/schemas/2015"}
MEDIA_NS = {"media": "http://search.yahoo.com/mrss/"}


def main():
    database = json.loads(DATABASE_PATH.read_text(encoding="utf-8"))
    channel = database.get("channel", {})
    channel_id = channel.get("id")
    if not channel_id:
        raise ValueError("videos.json must contain channel.id")

    feed_url = f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"
    request = urllib.request.Request(
        feed_url, headers={"User-Agent": "IT-ITeSPathsalaa-video-updater/1.0"}
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        feed = ET.parse(response).getroot()

    videos = database.setdefault("videos", [])
    known_ids = {video["id"] for video in videos if video.get("id")}
    added = []
    for entry in feed.findall("{http://www.w3.org/2005/Atom}entry"):
        video_id = entry.findtext("yt:videoId", namespaces=YOUTUBE_NS)
        if not video_id or video_id in known_ids:
            continue

        group = entry.find("media:group", MEDIA_NS)
        description = ""
        if group is not None:
            description = group.findtext("media:description", default="", namespaces=MEDIA_NS)
        added.append(
            {
                "id": video_id,
                "title": entry.findtext(
                    "{http://www.w3.org/2005/Atom}title", default=""
                ),
                "published": entry.findtext(
                    "{http://www.w3.org/2005/Atom}published", default=""
                ),
                "description": description,
            }
        )
        known_ids.add(video_id)

    if not added:
        print("No new videos found.")
        return

    videos.extend(added)
    videos.sort(key=lambda video: video.get("published", ""), reverse=True)
    DATABASE_PATH.write_text(
        json.dumps(database, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Added {len(added)} video(s).")


if __name__ == "__main__":
    main()
