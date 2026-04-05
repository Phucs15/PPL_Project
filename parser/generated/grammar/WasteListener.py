# Generated from grammar\Waste.g4 by ANTLR 4.9.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .WasteParser import WasteParser
else:
    from WasteParser import WasteParser

# This class defines a complete listener for a parse tree produced by WasteParser.
class WasteListener(ParseTreeListener):

    # Enter a parse tree produced by WasteParser#program.
    def enterProgram(self, ctx:WasteParser.ProgramContext):
        pass

    # Exit a parse tree produced by WasteParser#program.
    def exitProgram(self, ctx:WasteParser.ProgramContext):
        pass


    # Enter a parse tree produced by WasteParser#statement.
    def enterStatement(self, ctx:WasteParser.StatementContext):
        pass

    # Exit a parse tree produced by WasteParser#statement.
    def exitStatement(self, ctx:WasteParser.StatementContext):
        pass


    # Enter a parse tree produced by WasteParser#ruleStmt.
    def enterRuleStmt(self, ctx:WasteParser.RuleStmtContext):
        pass

    # Exit a parse tree produced by WasteParser#ruleStmt.
    def exitRuleStmt(self, ctx:WasteParser.RuleStmtContext):
        pass


    # Enter a parse tree produced by WasteParser#itemStmt.
    def enterItemStmt(self, ctx:WasteParser.ItemStmtContext):
        pass

    # Exit a parse tree produced by WasteParser#itemStmt.
    def exitItemStmt(self, ctx:WasteParser.ItemStmtContext):
        pass


    # Enter a parse tree produced by WasteParser#expression.
    def enterExpression(self, ctx:WasteParser.ExpressionContext):
        pass

    # Exit a parse tree produced by WasteParser#expression.
    def exitExpression(self, ctx:WasteParser.ExpressionContext):
        pass


    # Enter a parse tree produced by WasteParser#orExpr.
    def enterOrExpr(self, ctx:WasteParser.OrExprContext):
        pass

    # Exit a parse tree produced by WasteParser#orExpr.
    def exitOrExpr(self, ctx:WasteParser.OrExprContext):
        pass


    # Enter a parse tree produced by WasteParser#andExpr.
    def enterAndExpr(self, ctx:WasteParser.AndExprContext):
        pass

    # Exit a parse tree produced by WasteParser#andExpr.
    def exitAndExpr(self, ctx:WasteParser.AndExprContext):
        pass


    # Enter a parse tree produced by WasteParser#comparison.
    def enterComparison(self, ctx:WasteParser.ComparisonContext):
        pass

    # Exit a parse tree produced by WasteParser#comparison.
    def exitComparison(self, ctx:WasteParser.ComparisonContext):
        pass


    # Enter a parse tree produced by WasteParser#field.
    def enterField(self, ctx:WasteParser.FieldContext):
        pass

    # Exit a parse tree produced by WasteParser#field.
    def exitField(self, ctx:WasteParser.FieldContext):
        pass


    # Enter a parse tree produced by WasteParser#comparator.
    def enterComparator(self, ctx:WasteParser.ComparatorContext):
        pass

    # Exit a parse tree produced by WasteParser#comparator.
    def exitComparator(self, ctx:WasteParser.ComparatorContext):
        pass


    # Enter a parse tree produced by WasteParser#value.
    def enterValue(self, ctx:WasteParser.ValueContext):
        pass

    # Exit a parse tree produced by WasteParser#value.
    def exitValue(self, ctx:WasteParser.ValueContext):
        pass



del WasteParser