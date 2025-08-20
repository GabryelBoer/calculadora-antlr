# Generated from Calc.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .CalcParser import CalcParser
else:
    from CalcParser import CalcParser

# This class defines a complete listener for a parse tree produced by CalcParser.
class CalcListener(ParseTreeListener):

    # Enter a parse tree produced by CalcParser#program.
    def enterProgram(self, ctx:CalcParser.ProgramContext):
        pass

    # Exit a parse tree produced by CalcParser#program.
    def exitProgram(self, ctx:CalcParser.ProgramContext):
        pass


    # Enter a parse tree produced by CalcParser#stat.
    def enterStat(self, ctx:CalcParser.StatContext):
        pass

    # Exit a parse tree produced by CalcParser#stat.
    def exitStat(self, ctx:CalcParser.StatContext):
        pass


    # Enter a parse tree produced by CalcParser#assign.
    def enterAssign(self, ctx:CalcParser.AssignContext):
        pass

    # Exit a parse tree produced by CalcParser#assign.
    def exitAssign(self, ctx:CalcParser.AssignContext):
        pass


    # Enter a parse tree produced by CalcParser#print.
    def enterPrint(self, ctx:CalcParser.PrintContext):
        pass

    # Exit a parse tree produced by CalcParser#print.
    def exitPrint(self, ctx:CalcParser.PrintContext):
        pass


    # Enter a parse tree produced by CalcParser#read.
    def enterRead(self, ctx:CalcParser.ReadContext):
        pass

    # Exit a parse tree produced by CalcParser#read.
    def exitRead(self, ctx:CalcParser.ReadContext):
        pass


    # Enter a parse tree produced by CalcParser#expr.
    def enterExpr(self, ctx:CalcParser.ExprContext):
        pass

    # Exit a parse tree produced by CalcParser#expr.
    def exitExpr(self, ctx:CalcParser.ExprContext):
        pass


    # Enter a parse tree produced by CalcParser#exprRest.
    def enterExprRest(self, ctx:CalcParser.ExprRestContext):
        pass

    # Exit a parse tree produced by CalcParser#exprRest.
    def exitExprRest(self, ctx:CalcParser.ExprRestContext):
        pass


    # Enter a parse tree produced by CalcParser#term.
    def enterTerm(self, ctx:CalcParser.TermContext):
        pass

    # Exit a parse tree produced by CalcParser#term.
    def exitTerm(self, ctx:CalcParser.TermContext):
        pass


    # Enter a parse tree produced by CalcParser#termRest.
    def enterTermRest(self, ctx:CalcParser.TermRestContext):
        pass

    # Exit a parse tree produced by CalcParser#termRest.
    def exitTermRest(self, ctx:CalcParser.TermRestContext):
        pass


    # Enter a parse tree produced by CalcParser#factor.
    def enterFactor(self, ctx:CalcParser.FactorContext):
        pass

    # Exit a parse tree produced by CalcParser#factor.
    def exitFactor(self, ctx:CalcParser.FactorContext):
        pass


    # Enter a parse tree produced by CalcParser#factorRest.
    def enterFactorRest(self, ctx:CalcParser.FactorRestContext):
        pass

    # Exit a parse tree produced by CalcParser#factorRest.
    def exitFactorRest(self, ctx:CalcParser.FactorRestContext):
        pass


    # Enter a parse tree produced by CalcParser#base.
    def enterBase(self, ctx:CalcParser.BaseContext):
        pass

    # Exit a parse tree produced by CalcParser#base.
    def exitBase(self, ctx:CalcParser.BaseContext):
        pass



del CalcParser