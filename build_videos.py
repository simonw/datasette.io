from pathlib import Path
import re

from bs4 import BeautifulSoup as Soup
import markdown
import sqlite_utils

from build_blog_posts import split_front_matter

VIDEOS_DIR = Path("videos")
STATIC_DIR = Path("static")
DB_PATH = "content.db"
MARKDOWN_EXTENSIONS = ["extra"]


def text_from_html(html):
    "Plain text for the search index: the words of the transcript plus image alt text"
    soup = Soup(html, "html5lib")
    for img in soup.find_all("img"):
        img.replace_with(" {} ".format(img.get("alt") or ""))
    return re.sub(r"\s+", " ", soup.get_text(" ")).strip()


def parse_video(path, static_dir=STATIC_DIR):
    text = path.read_text(encoding="utf-8")
    metadata, body = split_front_matter(text, path)
    for key in ("title", "video_id"):
        if not metadata.get(key):
            raise ValueError("{} is missing {} in front matter".format(path, key))
    html = markdown.markdown(body, extensions=MARKDOWN_EXTENSIONS)
    soup = Soup(html, "html5lib")
    for img in soup.find_all("img"):
        src = img.get("src") or ""
        if not img.get("alt"):
            raise ValueError("{} has an image with no alt text: {}".format(path, src))
        # Images are served from static/, so a typo here would be a broken image
        if src.startswith("/static/") and not (
            Path(static_dir) / src[len("/static/") :]
        ).exists():
            raise ValueError("{} refers to missing image {}".format(path, src))
    duration = metadata.get("duration")
    return {
        "path": "/videos/{}".format(path.stem),
        "slug": path.stem,
        "source_path": str(path),
        "title": str(metadata["title"]),
        "video_id": str(metadata["video_id"]),
        "duration": str(duration) if duration is not None else None,
        "html": html,
        "body": text_from_html(html),
    }


def load_videos(db_path=DB_PATH, videos_dir=VIDEOS_DIR, static_dir=STATIC_DIR):
    # A missing directory just means no videos yet: git does not keep empty directories
    rows = [
        parse_video(path, static_dir) for path in sorted(Path(videos_dir).glob("*.md"))
    ]
    video_ids = [row["video_id"] for row in rows]
    if len(video_ids) != len(set(video_ids)):
        raise ValueError("Two files in {} have the same video_id".format(videos_dir))
    db = sqlite_utils.Database(db_path)
    # Rebuilt from scratch each time so a deleted or renamed file leaves no row behind
    db["videos"].drop(ignore=True)
    db["videos"].create(
        {
            "path": str,
            "slug": str,
            "source_path": str,
            "title": str,
            "video_id": str,
            "duration": str,
            "html": str,
            "body": str,
        },
        pk="path",
    )
    if rows:
        db["videos"].insert_all(rows)
    db["videos"].create_index(["video_id"], unique=True)
    return rows


if __name__ == "__main__":
    load_videos()
