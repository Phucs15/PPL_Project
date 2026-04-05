from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Sequence

from model.item import WasteItem
from model.rule import WasteRule
from parser.ast_nodes import ComparisonNode, ExpressionNode, LogicalNode


@dataclass(slots=True)
class ClassificationResult:
    item_name: str
    material: str
    confidence: float | None
    classification: str
    matched_rule: str | None

    def as_dict(self) -> dict[str, Any]:
        return {
            "item": self.item_name,
            "material": self.material,
            "confidence": None if self.confidence is None else round(self.confidence, 4),
            "classification": self.classification,
            "matched_rule": self.matched_rule,
        }


class WasteClassifier:
    def classify_items(
        self,
        items: Sequence[WasteItem],
        rules: Sequence[WasteRule],
    ) -> list[ClassificationResult]:
        return [self.classify_item(item, rules) for item in items]

    def classify_item(
        self,
        item: WasteItem,
        rules: Sequence[WasteRule],
    ) -> ClassificationResult:
        for rule in rules:
            if self._matches(rule.condition, item):
                return ClassificationResult(
                    item_name=item.name,
                    material=item.material,
                    confidence=item.confidence,
                    classification=rule.name,
                    matched_rule=rule.name,
                )

        return ClassificationResult(
            item_name=item.name,
            material=item.material,
            confidence=item.confidence,
            classification="unknown",
            matched_rule=None,
        )

    def _matches(self, node: ExpressionNode, item: WasteItem) -> bool:
        if isinstance(node, LogicalNode):
            left = self._matches(node.left, item)
            right = self._matches(node.right, item)
            return left and right if node.operator == "AND" else left or right
        return self._compare(node, item)

    def _compare(self, node: ComparisonNode, item: WasteItem) -> bool:
        actual = getattr(item, node.field, None)
        expected = node.value

        if node.operator == "==":
            return self._normalize(actual) == self._normalize(expected)

        actual_number = self._to_number(actual)
        expected_number = self._to_number(expected)
        if actual_number is None or expected_number is None:
            return False

        if node.operator == ">":
            return actual_number > expected_number
        if node.operator == ">=":
            return actual_number >= expected_number
        if node.operator == "<":
            return actual_number < expected_number
        if node.operator == "<=":
            return actual_number <= expected_number
        return False

    def _normalize(self, value: Any) -> str:
        return str(value).strip().lower()

    def _to_number(self, value: Any) -> float | None:
        if value is None:
            return None
        try:
            return float(value)
        except (TypeError, ValueError):
            return None
