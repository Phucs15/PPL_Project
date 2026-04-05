from __future__ import annotations

from dataclasses import dataclass
from typing import TypeAlias


@dataclass(slots=True)
class ComparisonNode:
    field: str
    operator: str
    value: str | float


@dataclass(slots=True)
class LogicalNode:
    operator: str
    left: "ExpressionNode"
    right: "ExpressionNode"


ExpressionNode: TypeAlias = ComparisonNode | LogicalNode


@dataclass(slots=True)
class RuleStatement:
    name: str
    condition: ExpressionNode


@dataclass(slots=True)
class ItemStatement:
    name: str
    material: str
    confidence: float | None = None


Statement: TypeAlias = RuleStatement | ItemStatement


@dataclass(slots=True)
class Program:
    statements: list[Statement]


def format_program_tree(program: Program) -> str:
    lines = ["program"]
    for statement in program.statements:
        if isinstance(statement, RuleStatement):
            lines.append(f"  ruleStmt({statement.name})")
            lines.extend(_format_expression(statement.condition, indent=4))
        else:
            lines.append(f'  itemStmt(name="{statement.name}", material="{statement.material}")')
            if statement.confidence is not None:
                lines.append(f"    confidence({statement.confidence:.2f})")
    return "\n".join(lines)


def _format_expression(node: ExpressionNode, indent: int) -> list[str]:
    prefix = " " * indent
    if isinstance(node, ComparisonNode):
        return [f"{prefix}comparison({node.field} {node.operator} {node.value!r})"]

    lines = [f"{prefix}{node.operator}"]
    lines.extend(_format_expression(node.left, indent + 2))
    lines.extend(_format_expression(node.right, indent + 2))
    return lines
