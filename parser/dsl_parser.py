from __future__ import annotations

import ast
import re
from dataclasses import dataclass
from typing import Any

from parser.ast_nodes import (
    ComparisonNode,
    ExpressionNode,
    ItemStatement,
    LogicalNode,
    Program,
    RuleStatement,
    Statement,
    format_program_tree,
)


@dataclass(slots=True)
class Token:
    kind: str
    value: Any
    index: int


TOKEN_REGEX = re.compile(
    "|".join(
        [
            r"(?P<WS>\s+)",
            r"(?P<COMMENT>\#.*?$)",
            r"(?P<RULE>\brule\b)",
            r"(?P<ITEM>\bitem\b)",
            r"(?P<MATERIAL>\bmaterial\b)",
            r"(?P<CONFIDENCE>\bconfidence\b)",
            r"(?P<AND>\bAND\b)",
            r"(?P<OR>\bOR\b)",
            r"(?P<GE>>=)",
            r"(?P<LE><=)",
            r"(?P<EQ>==)",
            r"(?P<GT>>)",
            r"(?P<LT><)",
            r"(?P<COLON>:)",
            r'(?P<STRING>"(?:\\.|[^"\\])*")',
            r"(?P<NUMBER>\d+(?:\.\d+)?)",
            r"(?P<IDENT>[A-Za-z_][A-Za-z0-9_]*)",
        ]
    ),
    re.MULTILINE,
)


def tokenize(text: str) -> list[Token]:
    tokens: list[Token] = []
    position = 0

    while position < len(text):
        match = TOKEN_REGEX.match(text, position)
        if match is None:
            snippet = text[position : position + 30]
            raise SyntaxError(f"Unexpected token near: {snippet!r}")

        kind = match.lastgroup or ""
        raw_value = match.group()
        position = match.end()

        if kind in {"WS", "COMMENT"}:
            continue

        value: Any = raw_value
        if kind == "STRING":
            value = ast.literal_eval(raw_value)
        elif kind == "NUMBER":
            value = float(raw_value)

        tokens.append(Token(kind=kind, value=value, index=match.start()))

    tokens.append(Token(kind="EOF", value=None, index=len(text)))
    return tokens


class WasteDSLParser:
    def __init__(self, text: str):
        self.tokens = tokenize(text)
        self.index = 0

    def parse(self) -> Program:
        statements: list[Statement] = []
        while not self._check("EOF"):
            statements.append(self._parse_statement())
        self._consume("EOF", "Expected end of DSL input.")
        return Program(statements=statements)

    def _parse_statement(self) -> Statement:
        if self._check("RULE"):
            return self._parse_rule()
        if self._check("ITEM"):
            return self._parse_item()
        token = self._peek()
        raise SyntaxError(f"Unexpected statement starting at index {token.index}.")

    def _parse_rule(self) -> RuleStatement:
        self._consume("RULE", "Expected `rule`.")
        name = self._consume("IDENT", "Expected rule name.").value
        self._consume("COLON", "Expected `:` after rule name.")
        condition = self._parse_expression()
        return RuleStatement(name=name, condition=condition)

    def _parse_item(self) -> ItemStatement:
        self._consume("ITEM", "Expected `item`.")
        name = self._consume("STRING", "Expected item name string.").value
        self._consume("MATERIAL", "Expected `material`.")
        material = self._consume("STRING", "Expected material string.").value
        confidence: float | None = None
        if self._match("CONFIDENCE"):
            confidence = self._consume("NUMBER", "Expected numeric confidence value.").value
        return ItemStatement(name=name, material=material, confidence=confidence)

    def _parse_expression(self) -> ExpressionNode:
        return self._parse_or()

    def _parse_or(self) -> ExpressionNode:
        node = self._parse_and()
        while self._match("OR"):
            node = LogicalNode(operator="OR", left=node, right=self._parse_and())
        return node

    def _parse_and(self) -> ExpressionNode:
        node = self._parse_comparison()
        while self._match("AND"):
            node = LogicalNode(operator="AND", left=node, right=self._parse_comparison())
        return node

    def _parse_comparison(self) -> ComparisonNode:
        field_token = self._advance()
        if field_token.kind not in {"IDENT", "MATERIAL", "CONFIDENCE"}:
            raise SyntaxError(f"Expected field name at index {field_token.index}.")

        comparator_token = self._advance()
        if comparator_token.kind not in {"EQ", "GT", "GE", "LT", "LE"}:
            raise SyntaxError(f"Expected comparator at index {comparator_token.index}.")

        value_token = self._advance()
        if value_token.kind not in {"STRING", "NUMBER"}:
            raise SyntaxError(f"Expected value at index {value_token.index}.")

        return ComparisonNode(
            field=str(field_token.value).lower(),
            operator=str(comparator_token.value),
            value=value_token.value,
        )

    def _match(self, *kinds: str) -> bool:
        if self._check(*kinds):
            self.index += 1
            return True
        return False

    def _consume(self, kind: str, message: str) -> Token:
        if self._check(kind):
            return self._advance()
        token = self._peek()
        raise SyntaxError(f"{message} Found `{token.kind}` at index {token.index}.")

    def _check(self, *kinds: str) -> bool:
        return self._peek().kind in kinds

    def _advance(self) -> Token:
        token = self._peek()
        self.index += 1
        return token

    def _peek(self) -> Token:
        return self.tokens[self.index]


def parse_dsl(text: str) -> Program:
    parser = WasteDSLParser(text)
    return parser.parse()


def format_parse_tree(program: Program) -> str:
    return format_program_tree(program)
