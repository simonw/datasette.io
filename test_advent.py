from pathlib import Path
import yaml

ADVENT_PATH = Path(__file__).parent / "advent.yaml"


def test_advent_yaml_is_valid():
    entries = yaml.safe_load(ADVENT_PATH.read_text())
    days = [(entry["year"], entry["day"]) for entry in entries]
    assert len(days) == len(set(days)), "duplicate day"
    for entry in entries:
        assert isinstance(entry["year"], int)
        assert isinstance(entry["day"], int) and 1 <= entry["day"] <= 25
        # Every entry needs these - the build turns them into table columns
        for key in ("title", "video_id", "notes"):
            assert entry.get(key), "day {} is missing {}".format(entry["day"], key)
        assert set(entry) <= {"year", "day", "title", "video_id", "link", "notes"}
