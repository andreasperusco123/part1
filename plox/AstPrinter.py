import sys
from Expr import Binary, Grouping, Literal, Unary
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




    
if __name__ == "__main__":


    expression = Binary(
        Unary(
            Token(TokenType.MINUS, "-", None, 1),
            Literal(123),
        ),
        Token(TokenType.STAR, "*", None, 1),
        Grouping(Literal(45.67)),
    )

    print(AstPrinter().print(expression))