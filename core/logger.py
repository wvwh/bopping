"""
BOPPING — Logger
Writes activity to logs/bopping.log with timestamps
"""

import os
import json
import logging
from datetime import datetime
from configs.config import LOG_FILE, LOG_DIR, DATA_DIR

os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s — %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

_logger = logging.getLogger("bopping")


def log(action: str, detail: str = "") -> None:
    _logger.info(f"{action} | {detail}")


def save_result(module: str, data: dict | list) -> str:
    """Persist a JSON result to data/ and return the filepath."""
    ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(DATA_DIR, f"{module}_{ts}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return path


def _flatten(value, indent: int = 0) -> list[str]:
    """Render nested dict/list data as aligned, human-readable text lines."""
    pad = "  " * indent
    lines: list[str] = []
    if isinstance(value, dict):
        for k, v in value.items():
            label = str(k).replace("_", " ").title()
            if isinstance(v, (dict, list)) and v:
                lines.append(f"{pad}{label}:")
                lines.extend(_flatten(v, indent + 1))
            else:
                lines.append(f"{pad}{label:<22} {v}")
    elif isinstance(value, list):
        for item in value:
            if isinstance(item, (dict, list)):
                lines.extend(_flatten(item, indent))
                lines.append(f"{pad}{'-' * 20}")
            else:
                lines.append(f"{pad}- {item}")
    else:
        lines.append(f"{pad}{value}")
    return lines


def save_report(module: str, title: str, data: dict | list,
                summary: list[str] | None = None) -> dict:
    """
    Persist BOTH a machine-readable JSON file and a formatted, human-readable
    .txt report to data/. Returns {"json": path, "report": path}.

    This is the 'nice report' saver: the .txt file is ready to read or share,
    the .json file is ready to parse.
    """
    ts_name = datetime.now().strftime("%Y%m%d_%H%M%S")
    ts_human = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    json_path = os.path.join(DATA_DIR, f"{module}_{ts_name}.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    report_path = os.path.join(DATA_DIR, f"{module}_{ts_name}.txt")
    width = 68
    out: list[str] = []
    out.append("=" * width)
    out.append(f"  BOPPING — {title}".upper())
    out.append(f"  Generated: {ts_human}")
    out.append("=" * width)
    out.append("")
    if summary:
        out.append("SUMMARY")
        out.append("-" * width)
        out.extend(f"  {line}" for line in summary)
        out.append("")
    out.append("DETAILS")
    out.append("-" * width)
    out.extend(f"  {line}" for line in _flatten(data))
    out.append("")
    out.append("=" * width)
    out.append("  Educational / authorised OSINT use only.")
    out.append("=" * width)
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")

    return {"json": json_path, "report": report_path}
