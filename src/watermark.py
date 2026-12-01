
import json
from datetime import datetime
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
WATERMARK_FILE = BASE_DIR / "watermarks.json"


def load_watermark(table_name):
    if not WATERMARK_FILE.exists():
        return None

    with open(WATERMARK_FILE, "r") as file:
        watermarks = json.load(file)

    saved_value = watermarks.get(table_name)

    if saved_value is None:
        return None

    return datetime.fromisoformat(saved_value)


def save_watermark(table_name, watermark):
    if WATERMARK_FILE.exists():
        with open(WATERMARK_FILE, "r") as file:
            watermarks = json.load(file)
    else:
        watermarks = {}

    watermarks[table_name] = watermark.isoformat()

    with open(WATERMARK_FILE, "w") as file:
        json.dump(watermarks, file, indent=4)
