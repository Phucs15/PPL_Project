from __future__ import annotations

import ast

from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener

from parser.ast_nodes import (
    ComparisonNode,
    ExpressionNode,
    ItemStatement,
    LogicalNode,
    Program,
    RuleStatement,
)
from parser.generated.grammar.WasteLexer import WasteLexer
from parser.generated.grammar.WasteParser import WasteParser
from parser.generated.grammar.WasteVisitor import WasteVisitor as GeneratedWasteVisitor


class RaisingSyntaxErrorListener(ErrorListener):
    def syntaxError(  # noqa: N802 - ANTLR callback name.
        self,
        recognizer,
        offending_symbol,
        line,
        column,
        message,
        error,
    ) -> None:
        raise SyntaxError(f"line {line}:{column} {message}")


class ASTBuilderVisitor(GeneratedWasteVisitor):
    def visitProgram(self, ctx: WasteParser.ProgramContext) -> Program:  # noqa: N802
        statements = [self.visit(statement) for statement in ctx.statement()]
        return Program(statements=statements)

    def visitStatement(self, ctx: WasteParser.StatementContext):  # noqa: N802
        if ctx.ruleStmt() is not None:
            return self.visit(ctx.ruleStmt())
        return self.visit(ctx.itemStmt())

    def visitRuleStmt(self, ctx: WasteParser.RuleStmtContext) -> RuleStatement:  # noqa: N802
        return RuleStatement(
            name=ctx.IDENT().getText(),
            condition=self.visit(ctx.expression()),
        )

    def visitItemStmt(self, ctx: WasteParser.ItemStmtContext) -> ItemStatement:  # noqa: N802
        raw_name, raw_material = ctx.STRING()
        confidence = float(ctx.NUMBER().getText()) if ctx.NUMBER() is not None else None
        return ItemStatement(
            name=_parse_string_token(raw_name.getText()),
            material=_parse_string_token(raw_material.getText()),
            confidence=confidence,
        )

    def visitExpression(self, ctx: WasteParser.ExpressionContext) -> ExpressionNode:  # noqa: N802
        return self.visit(ctx.orExpr())

    def visitOrExpr(self, ctx: WasteParser.OrExprContext) -> ExpressionNode:  # noqa: N802
        return _fold_logical_nodes(
            operator="OR",
            nodes=[self.visit(node) for node in ctx.andExpr()],
        )

    def visitAndExpr(self, ctx: WasteParser.AndExprContext) -> ExpressionNode:  # noqa: N802
        return _fold_logical_nodes(
            operator="AND",
            nodes=[self.visit(node) for node in ctx.comparison()],
        )

    def visitComparison(self, ctx: WasteParser.ComparisonContext) -> ComparisonNode:  # noqa: N802
        return ComparisonNode(
            field=self.visit(ctx.field()),
            operator=self.visit(ctx.comparator()),
            value=self.visit(ctx.value()),
        )

    def visitField(self, ctx: WasteParser.FieldContext) -> str:  # noqa: N802
        return ctx.getText().lower()

    def visitComparator(self, ctx: WasteParser.ComparatorContext) -> str:  # noqa: N802
        return ctx.getText()

    def visitValue(self, ctx: WasteParser.ValueContext) -> str | float:  # noqa: N802
        if ctx.STRING() is not None:
            return _parse_string_token(ctx.STRING().getText())
        return float(ctx.NUMBER().getText())


def parse_dsl_with_antlr(text: str) -> tuple[Program, str]:
    error_listener = RaisingSyntaxErrorListener()
    lexer = WasteLexer(InputStream(text))
    lexer.removeErrorListeners()
    lexer.addErrorListener(error_listener)

    stream = CommonTokenStream(lexer)
    parser = WasteParser(stream)
    parser.removeErrorListeners()
    parser.addErrorListener(error_listener)

    tree = parser.program()
    program = ASTBuilderVisitor().visit(tree)
    return program, tree.toStringTree(recog=parser)


def _fold_logical_nodes(operator: str, nodes: list[ExpressionNode]) -> ExpressionNode:
    current = nodes[0]
    for node in nodes[1:]:
        current = LogicalNode(operator=operator, left=current, right=node)
    return current


def _parse_string_token(token_text: str) -> str:
    return ast.literal_eval(token_text)
