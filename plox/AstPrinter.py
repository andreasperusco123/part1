import sys
from Expr import Binary, Grouping, Literal, Unary, Ternary
from Token import Token
from TokenType import TokenType




class AstPrinter:
    def print(self, expr):
        return expr.accept(self)

    def visitLiteralExpr(self,expr):
        if expr.value==None:
            return "nil"
        return str(expr.value)

    def visitBinaryExpr(self, expr):
        return f"({expr.operator.lexeme} {expr.left.accept(self)} {expr.right.accept(self)})"

    def visitGroupingExpr(self, expr):
        return f"(group {expr.Expression.accept(self)})"

    def visitUnaryExpr(self,expr):
        return f"({expr.operator.lexeme} {expr.right.accept(self)})"

    def visitTernaryExpr(self, expr):
        return f"({expr.condition.accept(self)} ? {expr.ifTrue.accept(self)} : {expr.ifFalse.accept(self)})"




    
if __name__ == "__main__":
    import Expr
    from Token import Token
    from TokenType import TokenType

    def tok(type, lexeme):
        return Token(type, lexeme, None, 1)

    printer = AstPrinter()

    # 1. Simple: 1 < 2 ? "yes" : "no"
    t1 = Expr.Ternary(
        Expr.Binary(Expr.Literal(1), tok(TokenType.LESS, "<"), Expr.Literal(2)),
        Expr.Literal("yes"),
        Expr.Literal("no"),
    )
    print(printer.print(t1))

    # 2. Nested in the else branch (the right-associative shape):
    #    true ? 1 : false ? 2 : 3   means   true ? 1 : (false ? 2 : 3)
    t2 = Expr.Ternary(
        Expr.Literal(True),
        Expr.Literal(1),
        Expr.Ternary(Expr.Literal(False), Expr.Literal(2), Expr.Literal(3)),
    )
    print(printer.print(t2))

    # 3. Ternary inside a binary: 10 + (x ? 1 : 2)
    t3 = Expr.Binary(
        Expr.Literal(10),
        tok(TokenType.PLUS, "+"),
        Expr.Grouping(
            Expr.Ternary(Expr.Literal("x"), Expr.Literal(1), Expr.Literal(2))
        ),
    )
    print(printer.print(t3))