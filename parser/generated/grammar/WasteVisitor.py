# Generated from grammar\Waste.g4 by ANTLR 4.9.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .WasteParser import WasteParser
else:
    from WasteParser import WasteParser

# This class defines a complete generic visitor for a parse tree produced by WasteParser.

class WasteVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by WasteParser#program.
    def visitProgram(self, ctx:WasteParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WasteParser#statement.
    def visitStatement(self, ctx:WasteParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WasteParser#ruleStmt.
    def visitRuleStmt(self, ctx:WasteParser.RuleStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WasteParser#itemStmt.
    def visitItemStmt(self, ctx:WasteParser.ItemStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WasteParser#expression.
    def visitExpression(self, ctx:WasteParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WasteParser#orExpr.
    def visitOrExpr(self, ctx:WasteParser.OrExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WasteParser#andExpr.
    def visitAndExpr(self, ctx:WasteParser.AndExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WasteParser#comparison.
    def visitComparison(self, ctx:WasteParser.ComparisonContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WasteParser#field.
    def visitField(self, ctx:WasteParser.FieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WasteParser#comparator.
    def visitComparator(self, ctx:WasteParser.ComparatorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WasteParser#value.
    def visitValue(self, ctx:WasteParser.ValueContext):
        return self.visitChildren(ctx)



del WasteParser