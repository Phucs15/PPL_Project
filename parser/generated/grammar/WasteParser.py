# Generated from grammar\Waste.g4 by ANTLR 4.9.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO


def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3\23")
        buf.write("N\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7\4\b")
        buf.write("\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\3\2\7\2\32\n\2")
        buf.write("\f\2\16\2\35\13\2\3\2\3\2\3\3\3\3\5\3#\n\3\3\4\3\4\3\4")
        buf.write("\3\4\3\4\3\5\3\5\3\5\3\5\3\5\3\5\5\5\60\n\5\3\6\3\6\3")
        buf.write("\7\3\7\3\7\7\7\67\n\7\f\7\16\7:\13\7\3\b\3\b\3\b\7\b?")
        buf.write("\n\b\f\b\16\bB\13\b\3\t\3\t\3\t\3\t\3\n\3\n\3\13\3\13")
        buf.write("\3\f\3\f\3\f\2\2\r\2\4\6\b\n\f\16\20\22\24\26\2\5\4\2")
        buf.write("\5\6\17\17\3\2\t\r\3\2\20\21\2G\2\33\3\2\2\2\4\"\3\2\2")
        buf.write("\2\6$\3\2\2\2\b)\3\2\2\2\n\61\3\2\2\2\f\63\3\2\2\2\16")
        buf.write(";\3\2\2\2\20C\3\2\2\2\22G\3\2\2\2\24I\3\2\2\2\26K\3\2")
        buf.write("\2\2\30\32\5\4\3\2\31\30\3\2\2\2\32\35\3\2\2\2\33\31\3")
        buf.write("\2\2\2\33\34\3\2\2\2\34\36\3\2\2\2\35\33\3\2\2\2\36\37")
        buf.write("\7\2\2\3\37\3\3\2\2\2 #\5\6\4\2!#\5\b\5\2\" \3\2\2\2\"")
        buf.write("!\3\2\2\2#\5\3\2\2\2$%\7\3\2\2%&\7\17\2\2&\'\7\16\2\2")
        buf.write("\'(\5\n\6\2(\7\3\2\2\2)*\7\4\2\2*+\7\21\2\2+,\7\5\2\2")
        buf.write(",/\7\21\2\2-.\7\6\2\2.\60\7\20\2\2/-\3\2\2\2/\60\3\2\2")
        buf.write("\2\60\t\3\2\2\2\61\62\5\f\7\2\62\13\3\2\2\2\638\5\16\b")
        buf.write("\2\64\65\7\b\2\2\65\67\5\16\b\2\66\64\3\2\2\2\67:\3\2")
        buf.write("\2\28\66\3\2\2\289\3\2\2\29\r\3\2\2\2:8\3\2\2\2;@\5\20")
        buf.write("\t\2<=\7\7\2\2=?\5\20\t\2><\3\2\2\2?B\3\2\2\2@>\3\2\2")
        buf.write("\2@A\3\2\2\2A\17\3\2\2\2B@\3\2\2\2CD\5\22\n\2DE\5\24\13")
        buf.write("\2EF\5\26\f\2F\21\3\2\2\2GH\t\2\2\2H\23\3\2\2\2IJ\t\3")
        buf.write("\2\2J\25\3\2\2\2KL\t\4\2\2L\27\3\2\2\2\7\33\"/8@")
        return buf.getvalue()


class WasteParser ( Parser ):

    grammarFileName = "Waste.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'rule'", "'item'", "'material'", "'confidence'", 
                     "'AND'", "'OR'", "'=='", "'>'", "'>='", "'<'", "'<='", 
                     "':'" ]

    symbolicNames = [ "<INVALID>", "RULE", "ITEM", "MATERIAL", "CONFIDENCE", 
                      "AND", "OR", "EQ", "GT", "GE", "LT", "LE", "COLON", 
                      "IDENT", "NUMBER", "STRING", "COMMENT", "WS" ]

    RULE_program = 0
    RULE_statement = 1
    RULE_ruleStmt = 2
    RULE_itemStmt = 3
    RULE_expression = 4
    RULE_orExpr = 5
    RULE_andExpr = 6
    RULE_comparison = 7
    RULE_field = 8
    RULE_comparator = 9
    RULE_value = 10

    ruleNames =  [ "program", "statement", "ruleStmt", "itemStmt", "expression", 
                   "orExpr", "andExpr", "comparison", "field", "comparator", 
                   "value" ]

    EOF = Token.EOF
    RULE=1
    ITEM=2
    MATERIAL=3
    CONFIDENCE=4
    AND=5
    OR=6
    EQ=7
    GT=8
    GE=9
    LT=10
    LE=11
    COLON=12
    IDENT=13
    NUMBER=14
    STRING=15
    COMMENT=16
    WS=17

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(WasteParser.EOF, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(WasteParser.StatementContext)
            else:
                return self.getTypedRuleContext(WasteParser.StatementContext,i)


        def getRuleIndex(self):
            return WasteParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = WasteParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 25
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==WasteParser.RULE or _la==WasteParser.ITEM:
                self.state = 22
                self.statement()
                self.state = 27
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 28
            self.match(WasteParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ruleStmt(self):
            return self.getTypedRuleContext(WasteParser.RuleStmtContext,0)


        def itemStmt(self):
            return self.getTypedRuleContext(WasteParser.ItemStmtContext,0)


        def getRuleIndex(self):
            return WasteParser.RULE_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStatement" ):
                listener.enterStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStatement" ):
                listener.exitStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = WasteParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_statement)
        try:
            self.state = 32
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [WasteParser.RULE]:
                self.enterOuterAlt(localctx, 1)
                self.state = 30
                self.ruleStmt()
                pass
            elif token in [WasteParser.ITEM]:
                self.enterOuterAlt(localctx, 2)
                self.state = 31
                self.itemStmt()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RuleStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RULE(self):
            return self.getToken(WasteParser.RULE, 0)

        def IDENT(self):
            return self.getToken(WasteParser.IDENT, 0)

        def COLON(self):
            return self.getToken(WasteParser.COLON, 0)

        def expression(self):
            return self.getTypedRuleContext(WasteParser.ExpressionContext,0)


        def getRuleIndex(self):
            return WasteParser.RULE_ruleStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRuleStmt" ):
                listener.enterRuleStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRuleStmt" ):
                listener.exitRuleStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRuleStmt" ):
                return visitor.visitRuleStmt(self)
            else:
                return visitor.visitChildren(self)




    def ruleStmt(self):

        localctx = WasteParser.RuleStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_ruleStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 34
            self.match(WasteParser.RULE)
            self.state = 35
            self.match(WasteParser.IDENT)
            self.state = 36
            self.match(WasteParser.COLON)
            self.state = 37
            self.expression()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ItemStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ITEM(self):
            return self.getToken(WasteParser.ITEM, 0)

        def STRING(self, i:int=None):
            if i is None:
                return self.getTokens(WasteParser.STRING)
            else:
                return self.getToken(WasteParser.STRING, i)

        def MATERIAL(self):
            return self.getToken(WasteParser.MATERIAL, 0)

        def CONFIDENCE(self):
            return self.getToken(WasteParser.CONFIDENCE, 0)

        def NUMBER(self):
            return self.getToken(WasteParser.NUMBER, 0)

        def getRuleIndex(self):
            return WasteParser.RULE_itemStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterItemStmt" ):
                listener.enterItemStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitItemStmt" ):
                listener.exitItemStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitItemStmt" ):
                return visitor.visitItemStmt(self)
            else:
                return visitor.visitChildren(self)




    def itemStmt(self):

        localctx = WasteParser.ItemStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_itemStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 39
            self.match(WasteParser.ITEM)
            self.state = 40
            self.match(WasteParser.STRING)
            self.state = 41
            self.match(WasteParser.MATERIAL)
            self.state = 42
            self.match(WasteParser.STRING)
            self.state = 45
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==WasteParser.CONFIDENCE:
                self.state = 43
                self.match(WasteParser.CONFIDENCE)
                self.state = 44
                self.match(WasteParser.NUMBER)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def orExpr(self):
            return self.getTypedRuleContext(WasteParser.OrExprContext,0)


        def getRuleIndex(self):
            return WasteParser.RULE_expression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpression" ):
                listener.enterExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpression" ):
                listener.exitExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpression" ):
                return visitor.visitExpression(self)
            else:
                return visitor.visitChildren(self)




    def expression(self):

        localctx = WasteParser.ExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_expression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 47
            self.orExpr()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OrExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def andExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(WasteParser.AndExprContext)
            else:
                return self.getTypedRuleContext(WasteParser.AndExprContext,i)


        def OR(self, i:int=None):
            if i is None:
                return self.getTokens(WasteParser.OR)
            else:
                return self.getToken(WasteParser.OR, i)

        def getRuleIndex(self):
            return WasteParser.RULE_orExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOrExpr" ):
                listener.enterOrExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOrExpr" ):
                listener.exitOrExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOrExpr" ):
                return visitor.visitOrExpr(self)
            else:
                return visitor.visitChildren(self)




    def orExpr(self):

        localctx = WasteParser.OrExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_orExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 49
            self.andExpr()
            self.state = 54
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==WasteParser.OR:
                self.state = 50
                self.match(WasteParser.OR)
                self.state = 51
                self.andExpr()
                self.state = 56
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AndExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def comparison(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(WasteParser.ComparisonContext)
            else:
                return self.getTypedRuleContext(WasteParser.ComparisonContext,i)


        def AND(self, i:int=None):
            if i is None:
                return self.getTokens(WasteParser.AND)
            else:
                return self.getToken(WasteParser.AND, i)

        def getRuleIndex(self):
            return WasteParser.RULE_andExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAndExpr" ):
                listener.enterAndExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAndExpr" ):
                listener.exitAndExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAndExpr" ):
                return visitor.visitAndExpr(self)
            else:
                return visitor.visitChildren(self)




    def andExpr(self):

        localctx = WasteParser.AndExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_andExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 57
            self.comparison()
            self.state = 62
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==WasteParser.AND:
                self.state = 58
                self.match(WasteParser.AND)
                self.state = 59
                self.comparison()
                self.state = 64
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComparisonContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def field(self):
            return self.getTypedRuleContext(WasteParser.FieldContext,0)


        def comparator(self):
            return self.getTypedRuleContext(WasteParser.ComparatorContext,0)


        def value(self):
            return self.getTypedRuleContext(WasteParser.ValueContext,0)


        def getRuleIndex(self):
            return WasteParser.RULE_comparison

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComparison" ):
                listener.enterComparison(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComparison" ):
                listener.exitComparison(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComparison" ):
                return visitor.visitComparison(self)
            else:
                return visitor.visitChildren(self)




    def comparison(self):

        localctx = WasteParser.ComparisonContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_comparison)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 65
            self.field()
            self.state = 66
            self.comparator()
            self.state = 67
            self.value()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FieldContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MATERIAL(self):
            return self.getToken(WasteParser.MATERIAL, 0)

        def CONFIDENCE(self):
            return self.getToken(WasteParser.CONFIDENCE, 0)

        def IDENT(self):
            return self.getToken(WasteParser.IDENT, 0)

        def getRuleIndex(self):
            return WasteParser.RULE_field

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterField" ):
                listener.enterField(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitField" ):
                listener.exitField(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitField" ):
                return visitor.visitField(self)
            else:
                return visitor.visitChildren(self)




    def field(self):

        localctx = WasteParser.FieldContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_field)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 69
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << WasteParser.MATERIAL) | (1 << WasteParser.CONFIDENCE) | (1 << WasteParser.IDENT))) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComparatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EQ(self):
            return self.getToken(WasteParser.EQ, 0)

        def GT(self):
            return self.getToken(WasteParser.GT, 0)

        def GE(self):
            return self.getToken(WasteParser.GE, 0)

        def LT(self):
            return self.getToken(WasteParser.LT, 0)

        def LE(self):
            return self.getToken(WasteParser.LE, 0)

        def getRuleIndex(self):
            return WasteParser.RULE_comparator

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComparator" ):
                listener.enterComparator(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComparator" ):
                listener.exitComparator(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComparator" ):
                return visitor.visitComparator(self)
            else:
                return visitor.visitChildren(self)




    def comparator(self):

        localctx = WasteParser.ComparatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_comparator)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 71
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << WasteParser.EQ) | (1 << WasteParser.GT) | (1 << WasteParser.GE) | (1 << WasteParser.LT) | (1 << WasteParser.LE))) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STRING(self):
            return self.getToken(WasteParser.STRING, 0)

        def NUMBER(self):
            return self.getToken(WasteParser.NUMBER, 0)

        def getRuleIndex(self):
            return WasteParser.RULE_value

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterValue" ):
                listener.enterValue(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitValue" ):
                listener.exitValue(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValue" ):
                return visitor.visitValue(self)
            else:
                return visitor.visitChildren(self)




    def value(self):

        localctx = WasteParser.ValueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_value)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 73
            _la = self._input.LA(1)
            if not(_la==WasteParser.NUMBER or _la==WasteParser.STRING):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





