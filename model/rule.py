from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class WasteRule:
    name: str
    condition: Any
