import pytest
import sqlite_utils

from build_videos import load_videos, parse_video

VIDEO = """---
title: Sign in with Bluesky
video_id: f6HoRQdFVXw
duration: "4:05"
---

Run `datasette --root` to sign in as [root](https://docs.datasette.io/).

![A terminal showing \\_internal and "quotes"](/static/videos/day-12-bluesky/frame-020.jpg)
*[0:20](https://www.youtube.com/watch?v=f6HoRQdFVXw&t=20s) The sign-in URL*
"""


def write_video(tmp_path, text=VIDEO, with_image=True):
    videos = tmp_path / "videos"
    videos.mkdir()
    path = videos / "day-12-bluesky.md"
    path.write_text(text)
    if with_image:
        frames = tmp_path / "static" / "videos" / "day-12-bluesky"
        frames.mkdir(parents=True)
        (frames / "frame-020.jpg").write_bytes(b"jpeg")
    return path


def test_parse_video(tmp_path):
    video = parse_video(write_video(tmp_path), tmp_path / "static")
    assert video["path"] == "/videos/day-12-bluesky"
    assert video["slug"] == "day-12-bluesky"
    assert video["title"] == "Sign in with Bluesky"
    assert video["video_id"] == "f6HoRQdFVXw"
    # Quoted in the front matter: YAML would read a bare 4:05 as the number 245
    assert video["duration"] == "4:05"
    assert "<code>datasette --root</code>" in video["html"]
    assert 'src="/static/videos/day-12-bluesky/frame-020.jpg"' in video["html"]
    # The search text has the words and the alt text but no markup or image paths
    assert video["body"] == (
        "Run datasette --root to sign in as root . "
        'A terminal showing _internal and "quotes" 0:20 The sign-in URL'
    )


def test_missing_image_is_an_error(tmp_path):
    path = write_video(tmp_path, with_image=False)
    with pytest.raises(ValueError, match="missing image"):
        parse_video(path, tmp_path / "static")


def test_image_without_alt_text_is_an_error(tmp_path):
    path = write_video(tmp_path, VIDEO.replace('A terminal showing \\_internal and "quotes"', ""))
    with pytest.raises(ValueError, match="no alt text"):
        parse_video(path, tmp_path / "static")


def test_missing_video_id_is_an_error(tmp_path):
    path = write_video(tmp_path, VIDEO.replace("video_id: f6HoRQdFVXw\n", ""))
    with pytest.raises(ValueError, match="missing video_id"):
        parse_video(path, tmp_path / "static")


def test_load_videos_replaces_existing_rows(tmp_path):
    path = write_video(tmp_path)
    db_path = str(tmp_path / "content.db")
    args = (db_path, tmp_path / "videos", tmp_path / "static")
    load_videos(*args)
    path.rename(path.with_name("day-12-atproto.md"))
    load_videos(*args)
    db = sqlite_utils.Database(db_path)
    assert [row["path"] for row in db["videos"].rows] == ["/videos/day-12-atproto"]


def test_videos_in_this_repo_parse():
    # Every transcript in videos/ must build, with all of its images present
    from build_videos import VIDEOS_DIR

    for path in sorted(VIDEOS_DIR.glob("*.md")):
        parse_video(path)


def test_load_videos_with_no_videos_directory(tmp_path):
    db_path = str(tmp_path / "content.db")
    assert load_videos(db_path, tmp_path / "videos", tmp_path / "static") == []
    assert sqlite_utils.Database(db_path)["videos"].count == 0
