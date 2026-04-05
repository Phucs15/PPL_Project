from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from engine.classifier import ClassificationResult, WasteClassifier
from model.item import WasteItem
from model.rule import WasteRule
from parser.antlr_parser import parse_dsl_with_antlr
from parser.ast_nodes import ItemStatement, Program, RuleStatement


@dataclass(slots=True)
class InterpretationResult:
    program: Program | Any
    items: list[WasteItem] = field(default_factory=list)
    rules: list[WasteRule] = field(default_factory=list)
    classifications: list[ClassificationResult] = field(default_factory=list)
    parse_tree: str = ""


class WasteVisitor:
    def __init__(self) -> None:
        self.items: list[WasteItem] = []
        self.rules: list[WasteRule] = []

    def visit_program(self, program: Program) -> None:
        for statement in program.statements:
            self.visit_statement(statement)

    def visit_statement(self, statement: RuleStatement | ItemStatement) -> None:
        if isinstance(statement, RuleStatement):
            self.visit_rule_statement(statement)
            return
        self.visit_item_statement(statement)

    def visit_rule_statement(self, statement: RuleStatement) -> None:
        self.rules.append(WasteRule(name=statement.name, condition=statement.condition))

    def visit_item_statement(self, statement: ItemStatement) -> None:
        self.items.append(
            WasteItem(
                name=statement.name,
                material=statement.material,
                confidence=statement.confidence,
                source_label=statement.name,
            )
        )


class WasteDSLInterpreter:
    def __init__(self, classifier: WasteClassifier | None = None) -> None:
        self.classifier = classifier or WasteClassifier()

    def interpret(self, dsl_text: str) -> InterpretationResult:
        try:
            program, parse_tree = parse_dsl_with_antlr(dsl_text)
        except SyntaxError as exc:
            raise ValueError(f"Failed to parse DSL: {exc}") from exc

        visitor = WasteVisitor()
        visitor.visit_program(program)
        classifications = self.classifier.classify_items(visitor.items, visitor.rules)

        return InterpretationResult(
            program=program,
            items=visitor.items,
            rules=visitor.rules,
            classifications=classifications,
            parse_tree=parse_tree,
        )
