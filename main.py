from antlr4 import InputStream, CommonTokenStream
from CalcLexer import CalcLexer
from CalcParser import CalcParser
from CalcVisitor import CalcVisitor


class EvalVisitor(CalcVisitor):
    def __init__(self):
        self.memory = {}

    def visitProgram(self, ctx):
        for stat in ctx.stat():
            self.visit(stat)

    def visitAssign(self, ctx):
        var = ctx.ID().getText()
        value = self.visit(ctx.expr())
        self.memory[var] = value
        return value

    def visitPrint(self, ctx):
        value = self.visit(ctx.expr())
        print(value)
        return value

    def visitRead(self, ctx):
        var = ctx.ID().getText()
        try:
            value = float(input(f"Digite o valor para {var}: "))
            self.memory[var] = value
            return value
        except ValueError:
            print(f"Erro: valor inválido para {var}")
            return None

    def visitExpr(self, ctx):
        val = self.visit(ctx.term())
        return self._visitExprRest(val, ctx.exprRest())

    def _visitExprRest(self, left, ctx):
        if ctx.getChildCount() == 0:
            return left
        op = ctx.getChild(0).getText()
        right = self.visit(ctx.term())
        result = left + right if op == '+' else left - right
        return self._visitExprRest(result, ctx.exprRest())

    def visitTerm(self, ctx):
        val = self.visit(ctx.factor())
        return self._visitTermRest(val, ctx.termRest())

    def _visitTermRest(self, left, ctx):
        if ctx.getChildCount() == 0:
            return left
        op = ctx.getChild(0).getText()
        right = self.visit(ctx.factor())
        if op == '*':
            result = left * right
        else:
            if right == 0:
                print("Erro: divisão por zero")
                return None
            result = left / right
        return self._visitTermRest(result, ctx.termRest())

    def visitFactor(self, ctx):
        val = self.visit(ctx.base())
        return self._visitFactorRest(val, ctx.factorRest())

    def _visitFactorRest(self, left, ctx):
        if ctx.getChildCount() == 0:
            return left
        right = self.visit(ctx.base())
        result = left ** right
        return self._visitFactorRest(result, ctx.factorRest())

    def visitBase(self, ctx):
        if ctx.NUMBER():
            return float(ctx.NUMBER().getText())
        elif ctx.ID():
            var = ctx.ID().getText()
            if var in self.memory:
                return self.memory[var]
            else:
                print(f"Erro: variável '{var}' não definida")
                return None
        else:
            return self.visit(ctx.expr())

def calc(line) -> float:
    input_stream = InputStream(line)

    # lexing
    lexer = CalcLexer(input_stream)
    stream = CommonTokenStream(lexer)

    # parsing
    parser = CalcParser(stream)
    tree = parser.expr()

    # use customized visitor to traverse AST
    visitor = EvalVisitor()
    return visitor.visit(tree)



if __name__ == '__main__':
    while True:
        print(">>> ", end='')
        line = input()
        print(calc(line))

import sys
from antlr4 import *
from CalcLexer import CalcLexer
from CalcParser import CalcParser
from CalcVisitor import CalcVisitor


class EvalVisitor(CalcVisitor):
    def __init__(self):
        self.memory = {}

    def visitProgram(self, ctx):
        for stat in ctx.stat():
            self.visit(stat)

    def visitAssign(self, ctx):
        var = ctx.ID().getText()
        value = self.visit(ctx.expr())
        self.memory[var] = value
        return value

    def visitPrint(self, ctx):
        value = self.visit(ctx.expr())
        print(value)
        return value

    def visitRead(self, ctx):
        var = ctx.ID().getText()
        try:
            value = float(input(f"Digite o valor para {var}: "))
            self.memory[var] = value
            return value
        except ValueError:
            print(f"Erro: valor inválido para {var}")
            return None

    def visitExpr(self, ctx):
        val = self.visit(ctx.term())
        return self._visitExprRest(val, ctx.exprRest())

    def _visitExprRest(self, left, ctx):
        if ctx.getChildCount() == 0:
            return left
        op = ctx.getChild(0).getText()
        right = self.visit(ctx.term())
        result = left + right if op == '+' else left - right
        return self._visitExprRest(result, ctx.exprRest())

    def visitTerm(self, ctx):
        val = self.visit(ctx.factor())
        return self._visitTermRest(val, ctx.termRest())

    def _visitTermRest(self, left, ctx):
        if ctx.getChildCount() == 0:
            return left
        op = ctx.getChild(0).getText()
        right = self.visit(ctx.factor())
        if op == '*':
            result = left * right
        else:
            if right == 0:
                print("Erro: divisão por zero")
                return None
            result = left / right
        return self._visitTermRest(result, ctx.termRest())

    def visitFactor(self, ctx):
        val = self.visit(ctx.base())
        return self._visitFactorRest(val, ctx.factorRest())

    def _visitFactorRest(self, left, ctx):
        if ctx.getChildCount() == 0:
            return left
        right = self.visit(ctx.base())
        result = left ** right
        return self._visitFactorRest(result, ctx.factorRest())

    def visitBase(self, ctx):
        if ctx.NUMBER():
            return float(ctx.NUMBER().getText())
        elif ctx.ID():
            var = ctx.ID().getText()
            if var in self.memory:
                return self.memory[var]
            else:
                print(f"Erro: variável '{var}' não definida")
                return None
        else:
            return self.visit(ctx.expr())

def main():
    visitor = EvalVisitor()
    print("Calculadora ANTLR4 - Digite comandos. Ctrl+D para sair.")
    while True:
        try:
            line = input('> ')
        except EOFError:
            break
        if not line.strip():
            continue
        input_stream = InputStream(line)
        lexer = CalcLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = CalcParser(stream)
        tree = parser.stat()
        visitor.visit(tree)

if __name__ == '__main__':
    main()
