# Mangle path so we can run the import
import sys

sys.path.append("plugins")

from advent import load_advent_days


def test_load_advent_days(tmp_path):
    path = tmp_path / "advent.yaml"
    path.write_text(
        "- day: 1\n  title: One\n  video_id: abc\n  notes: Hello\n"
        "- day: 3\n  title: Three\n  video_id: def\n  notes: Hi\n"
        "- day: 4\n  title: No video yet\n"
    )
    days = load_advent_days(path)
    assert [d["day"] for d in days] == list(range(1, 26))
    assert [d["day"] for d in days if d["open"]] == [1, 3]
    assert days[0]["title"] == "One"
    assert days[2]["video_id"] == "def"


def test_real_advent_yaml_is_valid():
    days = load_advent_days()
    assert len(days) == 25
    for day in days:
        if day["open"]:
            assert day["title"] and day["video_id"] and day["notes"]
