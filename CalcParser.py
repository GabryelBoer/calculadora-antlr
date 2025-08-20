# Generated from Calc.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,13,89,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,1,0,4,0,26,8,0,11,
        0,12,0,27,1,1,1,1,1,1,1,1,3,1,34,8,1,1,2,1,2,1,2,1,2,1,3,1,3,1,3,
        1,4,1,4,1,4,1,5,1,5,1,5,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,3,6,57,8,
        6,1,7,1,7,1,7,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,3,8,70,8,8,1,9,1,9,
        1,9,1,10,1,10,1,10,1,10,3,10,79,8,10,1,11,1,11,1,11,1,11,1,11,1,
        11,3,11,87,8,11,1,11,0,0,12,0,2,4,6,8,10,12,14,16,18,20,22,0,0,87,
        0,25,1,0,0,0,2,33,1,0,0,0,4,35,1,0,0,0,6,39,1,0,0,0,8,42,1,0,0,0,
        10,45,1,0,0,0,12,56,1,0,0,0,14,58,1,0,0,0,16,69,1,0,0,0,18,71,1,
        0,0,0,20,78,1,0,0,0,22,86,1,0,0,0,24,26,3,2,1,0,25,24,1,0,0,0,26,
        27,1,0,0,0,27,25,1,0,0,0,27,28,1,0,0,0,28,1,1,0,0,0,29,34,3,4,2,
        0,30,34,3,6,3,0,31,34,3,8,4,0,32,34,3,10,5,0,33,29,1,0,0,0,33,30,
        1,0,0,0,33,31,1,0,0,0,33,32,1,0,0,0,34,3,1,0,0,0,35,36,5,11,0,0,
        36,37,5,1,0,0,37,38,3,10,5,0,38,5,1,0,0,0,39,40,5,2,0,0,40,41,3,
        10,5,0,41,7,1,0,0,0,42,43,5,3,0,0,43,44,5,11,0,0,44,9,1,0,0,0,45,
        46,3,14,7,0,46,47,3,12,6,0,47,11,1,0,0,0,48,49,5,4,0,0,49,50,3,14,
        7,0,50,51,3,12,6,0,51,57,1,0,0,0,52,53,5,5,0,0,53,54,3,14,7,0,54,
        55,3,12,6,0,55,57,1,0,0,0,56,48,1,0,0,0,56,52,1,0,0,0,56,57,1,0,
        0,0,57,13,1,0,0,0,58,59,3,18,9,0,59,60,3,16,8,0,60,15,1,0,0,0,61,
        62,5,6,0,0,62,63,3,18,9,0,63,64,3,16,8,0,64,70,1,0,0,0,65,66,5,7,
        0,0,66,67,3,18,9,0,67,68,3,16,8,0,68,70,1,0,0,0,69,61,1,0,0,0,69,
        65,1,0,0,0,69,70,1,0,0,0,70,17,1,0,0,0,71,72,3,22,11,0,72,73,3,20,
        10,0,73,19,1,0,0,0,74,75,5,8,0,0,75,76,3,22,11,0,76,77,3,20,10,0,
        77,79,1,0,0,0,78,74,1,0,0,0,78,79,1,0,0,0,79,21,1,0,0,0,80,81,5,
        9,0,0,81,82,3,10,5,0,82,83,5,10,0,0,83,87,1,0,0,0,84,87,5,12,0,0,
        85,87,5,11,0,0,86,80,1,0,0,0,86,84,1,0,0,0,86,85,1,0,0,0,87,23,1,
        0,0,0,6,27,33,56,69,78,86
    ]

class CalcParser ( Parser ):

    grammarFileName = "Calc.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'='", "'print'", "'read'", "'+'", "'-'", 
                     "'*'", "'/'", "'^'", "'('", "')'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "ID", "NUMBER", 
                      "WS" ]

    RULE_program = 0
    RULE_stat = 1
    RULE_assign = 2
    RULE_print = 3
    RULE_read = 4
    RULE_expr = 5
    RULE_exprRest = 6
    RULE_term = 7
    RULE_termRest = 8
    RULE_factor = 9
    RULE_factorRest = 10
    RULE_base = 11

    ruleNames =  [ "program", "stat", "assign", "print", "read", "expr", 
                   "exprRest", "term", "termRest", "factor", "factorRest", 
                   "base" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    ID=11
    NUMBER=12
    WS=13

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def stat(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(CalcParser.StatContext)
            else:
                return self.getTypedRuleContext(CalcParser.StatContext,i)


        def getRuleIndex(self):
            return CalcParser.RULE_program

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

        localctx = CalcParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 25 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 24
                self.stat()
                self.state = 27 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 6668) != 0)):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def assign(self):
            return self.getTypedRuleContext(CalcParser.AssignContext,0)


        def print_(self):
            return self.getTypedRuleContext(CalcParser.PrintContext,0)


        def read(self):
            return self.getTypedRuleContext(CalcParser.ReadContext,0)


        def expr(self):
            return self.getTypedRuleContext(CalcParser.ExprContext,0)


        def getRuleIndex(self):
            return CalcParser.RULE_stat

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStat" ):
                listener.enterStat(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStat" ):
                listener.exitStat(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStat" ):
                return visitor.visitStat(self)
            else:
                return visitor.visitChildren(self)




    def stat(self):

        localctx = CalcParser.StatContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_stat)
        try:
            self.state = 33
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 29
                self.assign()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 30
                self.print_()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 31
                self.read()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 32
                self.expr()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(CalcParser.ID, 0)

        def expr(self):
            return self.getTypedRuleContext(CalcParser.ExprContext,0)


        def getRuleIndex(self):
            return CalcParser.RULE_assign

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAssign" ):
                listener.enterAssign(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAssign" ):
                listener.exitAssign(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssign" ):
                return visitor.visitAssign(self)
            else:
                return visitor.visitChildren(self)




    def assign(self):

        localctx = CalcParser.AssignContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_assign)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 35
            self.match(CalcParser.ID)
            self.state = 36
            self.match(CalcParser.T__0)
            self.state = 37
            self.expr()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrintContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(CalcParser.ExprContext,0)


        def getRuleIndex(self):
            return CalcParser.RULE_print

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrint" ):
                listener.enterPrint(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrint" ):
                listener.exitPrint(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrint" ):
                return visitor.visitPrint(self)
            else:
                return visitor.visitChildren(self)




    def print_(self):

        localctx = CalcParser.PrintContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_print)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 39
            self.match(CalcParser.T__1)
            self.state = 40
            self.expr()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReadContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(CalcParser.ID, 0)

        def getRuleIndex(self):
            return CalcParser.RULE_read

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRead" ):
                listener.enterRead(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRead" ):
                listener.exitRead(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRead" ):
                return visitor.visitRead(self)
            else:
                return visitor.visitChildren(self)




    def read(self):

        localctx = CalcParser.ReadContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_read)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 42
            self.match(CalcParser.T__2)
            self.state = 43
            self.match(CalcParser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def term(self):
            return self.getTypedRuleContext(CalcParser.TermContext,0)


        def exprRest(self):
            return self.getTypedRuleContext(CalcParser.ExprRestContext,0)


        def getRuleIndex(self):
            return CalcParser.RULE_expr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpr" ):
                listener.enterExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpr" ):
                listener.exitExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr" ):
                return visitor.visitExpr(self)
            else:
                return visitor.visitChildren(self)




    def expr(self):

        localctx = CalcParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_expr)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 45
            self.term()
            self.state = 46
            self.exprRest()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprRestContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def term(self):
            return self.getTypedRuleContext(CalcParser.TermContext,0)


        def exprRest(self):
            return self.getTypedRuleContext(CalcParser.ExprRestContext,0)


        def getRuleIndex(self):
            return CalcParser.RULE_exprRest

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExprRest" ):
                listener.enterExprRest(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExprRest" ):
                listener.exitExprRest(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExprRest" ):
                return visitor.visitExprRest(self)
            else:
                return visitor.visitChildren(self)




    def exprRest(self):

        localctx = CalcParser.ExprRestContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_exprRest)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 56
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [4]:
                self.state = 48
                self.match(CalcParser.T__3)
                self.state = 49
                self.term()
                self.state = 50
                self.exprRest()
                pass
            elif token in [5]:
                self.state = 52
                self.match(CalcParser.T__4)
                self.state = 53
                self.term()
                self.state = 54
                self.exprRest()
                pass
            elif token in [-1, 2, 3, 9, 10, 11, 12]:
                pass
            else:
                pass
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TermContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def factor(self):
            return self.getTypedRuleContext(CalcParser.FactorContext,0)


        def termRest(self):
            return self.getTypedRuleContext(CalcParser.TermRestContext,0)


        def getRuleIndex(self):
            return CalcParser.RULE_term

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTerm" ):
                listener.enterTerm(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTerm" ):
                listener.exitTerm(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTerm" ):
                return visitor.visitTerm(self)
            else:
                return visitor.visitChildren(self)




    def term(self):

        localctx = CalcParser.TermContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_term)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 58
            self.factor()
            self.state = 59
            self.termRest()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TermRestContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def factor(self):
            return self.getTypedRuleContext(CalcParser.FactorContext,0)


        def termRest(self):
            return self.getTypedRuleContext(CalcParser.TermRestContext,0)


        def getRuleIndex(self):
            return CalcParser.RULE_termRest

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTermRest" ):
                listener.enterTermRest(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTermRest" ):
                listener.exitTermRest(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTermRest" ):
                return visitor.visitTermRest(self)
            else:
                return visitor.visitChildren(self)




    def termRest(self):

        localctx = CalcParser.TermRestContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_termRest)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 69
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [6]:
                self.state = 61
                self.match(CalcParser.T__5)
                self.state = 62
                self.factor()
                self.state = 63
                self.termRest()
                pass
            elif token in [7]:
                self.state = 65
                self.match(CalcParser.T__6)
                self.state = 66
                self.factor()
                self.state = 67
                self.termRest()
                pass
            elif token in [-1, 2, 3, 4, 5, 9, 10, 11, 12]:
                pass
            else:
                pass
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FactorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def base(self):
            return self.getTypedRuleContext(CalcParser.BaseContext,0)


        def factorRest(self):
            return self.getTypedRuleContext(CalcParser.FactorRestContext,0)


        def getRuleIndex(self):
            return CalcParser.RULE_factor

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFactor" ):
                listener.enterFactor(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFactor" ):
                listener.exitFactor(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFactor" ):
                return visitor.visitFactor(self)
            else:
                return visitor.visitChildren(self)




    def factor(self):

        localctx = CalcParser.FactorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_factor)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 71
            self.base()
            self.state = 72
            self.factorRest()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FactorRestContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def base(self):
            return self.getTypedRuleContext(CalcParser.BaseContext,0)


        def factorRest(self):
            return self.getTypedRuleContext(CalcParser.FactorRestContext,0)


        def getRuleIndex(self):
            return CalcParser.RULE_factorRest

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFactorRest" ):
                listener.enterFactorRest(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFactorRest" ):
                listener.exitFactorRest(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFactorRest" ):
                return visitor.visitFactorRest(self)
            else:
                return visitor.visitChildren(self)




    def factorRest(self):

        localctx = CalcParser.FactorRestContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_factorRest)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 78
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==8:
                self.state = 74
                self.match(CalcParser.T__7)
                self.state = 75
                self.base()
                self.state = 76
                self.factorRest()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BaseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(CalcParser.ExprContext,0)


        def NUMBER(self):
            return self.getToken(CalcParser.NUMBER, 0)

        def ID(self):
            return self.getToken(CalcParser.ID, 0)

        def getRuleIndex(self):
            return CalcParser.RULE_base

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBase" ):
                listener.enterBase(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBase" ):
                listener.exitBase(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBase" ):
                return visitor.visitBase(self)
            else:
                return visitor.visitChildren(self)




    def base(self):

        localctx = CalcParser.BaseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_base)
        try:
            self.state = 86
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [9]:
                self.enterOuterAlt(localctx, 1)
                self.state = 80
                self.match(CalcParser.T__8)
                self.state = 81
                self.expr()
                self.state = 82
                self.match(CalcParser.T__9)
                pass
            elif token in [12]:
                self.enterOuterAlt(localctx, 2)
                self.state = 84
                self.match(CalcParser.NUMBER)
                pass
            elif token in [11]:
                self.enterOuterAlt(localctx, 3)
                self.state = 85
                self.match(CalcParser.ID)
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





