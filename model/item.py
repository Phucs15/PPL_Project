from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class WasteItem:
    name: str
    material: str
    confidence: float | None = None
    source_label: str | None = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "material": self.material,
            "confidence": None if self.confidence is None else round(self.confidence, 4),
            "source_label": self.source_label,
        }
