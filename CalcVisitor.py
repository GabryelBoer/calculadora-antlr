# Generated from Calc.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .CalcParser import CalcParser
else:
    from CalcParser import CalcParser

# This class defines a complete generic visitor for a parse tree produced by CalcParser.

class CalcVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by CalcParser#program.
    def visitProgram(self, ctx:CalcParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#stat.
    def visitStat(self, ctx:CalcParser.StatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#assign.
    def visitAssign(self, ctx:CalcParser.AssignContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#print.
    def visitPrint(self, ctx:CalcParser.PrintContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#read.
    def visitRead(self, ctx:CalcParser.ReadContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#expr.
    def visitExpr(self, ctx:CalcParser.ExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#exprRest.
    def visitExprRest(self, ctx:CalcParser.ExprRestContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#term.
    def visitTerm(self, ctx:CalcParser.TermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#termRest.
    def visitTermRest(self, ctx:CalcParser.TermRestContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#factor.
    def visitFactor(self, ctx:CalcParser.FactorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#factorRest.
    def visitFactorRest(self, ctx:CalcParser.FactorRestContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#base.
    def visitBase(self, ctx:CalcParser.BaseContext):
        return self.visitChildren(ctx)



del CalcParser