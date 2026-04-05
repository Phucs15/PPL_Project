from __future__ import annotations

from typing import Any

DEFAULT_RULES = "\n".join(
    [
        'rule recyclable: material == "plastic" OR material == "metal" OR material == "glass" OR material == "paper"',
        'rule organic: material == "organic"',
        'rule hazardous: material == "hazardous"',
    ]
)


def generate_item_statement(item: dict[str, Any]) -> str:
    name = _escape_string(str(item["name"]))
    material = _escape_string(str(item["material"]))
    parts = [f'item "{name}" material "{material}"']

    confidence = item.get("confidence")
    if confidence is not None:
        parts.append(f"confidence {float(confidence):.2f}")
    return " ".join(parts)


def build_program(
    mapped_items: list[dict[str, Any]],
    rules_block: str | None = DEFAULT_RULES,
) -> str:
    sections: list[str] = []
    if rules_block and rules_block.strip():
        sections.append(rules_block.strip())

    item_lines = [generate_item_statement(item) for item in mapped_items]
    if item_lines:
        sections.append("\n".join(item_lines))

    if not sections:
        sections.append(DEFAULT_RULES)
    return "\n\n".join(sections)


def _escape_string(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')
