from datasette import hookimpl
from pathlib import Path
import yaml

ADVENT_PATH = Path(__file__).parent / "advent.yaml"
TOTAL_DAYS = 25


def load_advent_days(path=ADVENT_PATH):
    """
    Returns a list of 25 dictionaries, one for each door of the calendar.

    Days with an entry in advent.yaml have "open": True plus their
    title, video_id, notes and optional link. Other days are closed.
    """
    entries = {}
    for entry in yaml.safe_load(Path(path).read_text()) or []:
        if entry.get("video_id"):
            entries[int(entry["day"])] = entry
    days = []
    for day in range(1, TOTAL_DAYS + 1):
        entry = entries.get(day)
        if entry:
            days.append(dict(entry, day=day, open=True))
        else:
            days.append({"day": day, "open": False})
    return days


@hookimpl
def extra_template_vars():
    return {"advent_days": load_advent_days}
