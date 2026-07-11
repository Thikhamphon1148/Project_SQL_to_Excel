import json
from datetime import datetime
from pathlib import Path


def _history_path(output_dir):
    return Path(output_dir) / "history.json"


def read_history(output_dir):
    path = _history_path(output_dir)
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def append_history(output_dir, entry):
    path = _history_path(output_dir)
    history = read_history(output_dir)
    entry = {"timestamp": datetime.now().isoformat(timespec="seconds"), **entry}
    history.insert(0, entry)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(history, ensure_ascii=False, indent=2), encoding="utf-8")
    return entry
