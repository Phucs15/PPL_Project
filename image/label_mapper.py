from __future__ import annotations

from typing import Any


LABEL_TO_MATERIAL = {
    "banana": "organic",
    "banana peel": "organic",
    "battery": "hazardous",
    "bottle": "plastic",
    "can": "metal",
    "cup": "plastic",
    "paper": "paper",
    "plastic bag": "plastic",
    "wine glass": "glass",
}


def infer_material(label: str) -> str:
    normalized = label.strip().lower()
    if normalized in LABEL_TO_MATERIAL:
        return LABEL_TO_MATERIAL[normalized]

    keyword_rules = {
        "banana": "organic",
        "battery": "hazardous",
        "bottle": "plastic",
        "can": "metal",
        "glass": "glass",
        "paper": "paper",
        "cup": "plastic",
        "bag": "plastic",
    }

    for keyword, material in keyword_rules.items():
        if keyword in normalized:
            return material
    return "unknown"


def map_detections(detections: list[dict[str, Any]]) -> list[dict[str, Any]]:
    mapped_items: list[dict[str, Any]] = []
    for detection in detections:
        label = str(detection.get("label", "unknown")).strip().lower()
        mapped_items.append(
            {
                "name": label,
                "material": infer_material(label),
                "confidence": _maybe_float(detection.get("confidence")),
                "source_label": label,
            }
        )
    return mapped_items


def _maybe_float(value: Any) -> float | None:
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None
