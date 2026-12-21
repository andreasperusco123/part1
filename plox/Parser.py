from TokenType import TokenType
import sys

import Expr
import Error


#prob need to re read 80-100 to reunderstand ts

class Parser:
    tokens = []
    current = 0

    def __init__(self,tokens):
        self.tokens=tokens
        self.current=0

    def expression(self):
        return self.comma()

    def comma(self):
        expr =  self.equality()
        while self.match(TokenType.COMMA):
            operator = self.previous()
            right = self.equality()
            expr = Expr.Binary(expr, operator, right)

        return expr

    """
        def unary(self):
        if self.match(TokenType.BANG, TokenType.MINUS):
            operator = self.previous()
            right = self.unary()
            return Expr.Unary(operator,right)

        return self.primary()
    
    
    """

    def ternary(self):
        if self.match(TokenType.COLON, TokenType.QUESTION):
            condition=self.previous()
            right= self.ternary()
            return Expr.Ternary(condition, )



    def equality(self):
        expr = self.comparision()
        while self.match(TokenType.BANG_EQUAL, TokenType.EQUAL_EQUAL):
            operator = self.previous()
            right = self.comparision()
            expr = Expr.Binary(expr, operator, right)

        return expr

    def comparision(self):
        expr = self.term()

        while self.match(TokenType.GREATER, TokenType.GREATER_EQUAL, TokenType.LESS, TokenType.LESS_EQUAL):
            operator = self.previous()
            right = self.term()
            expr = Expr.Binary(expr, operator, right)

        return expr

    def term(self):
        expr = self.factor()

        while self.match(TokenType.PLUS, TokenType.MINUS):
            operator = self.previous()
            right = self.factor()
            expr = Expr.Binary(expr, operator, right)

        return expr

    def factor(self):
        expr = self.unary()
        while self.match(TokenType.SLASH, TokenType.STAR):
            operator = self.previous()
            right = self.unary()
            expr = Expr.Binary(expr, operator, right)

        return expr
    

    def unary(self):
        if self.match(TokenType.BANG, TokenType.MINUS):
            operator = self.previous()
            right = self.unary()
            return Expr.Unary(operator,right)

        return self.primary()

    def primary(self):
        if self.match(TokenType.FALSE):
            return Expr.Literal(False)
        if self.match(TokenType.TRUE):
            return Expr.Literal(True)
        if self.match(TokenType.NIL):
            return Expr.Literal(None)
        if self.match(TokenType.NUMBER, TokenType.STRING):
            return Expr.Literal(self.previous().literal)

        if self.match(TokenType.LEFT_PAREN):
            expr = self.expression()
            self.consume(TokenType.RIGHT_PAREN, "Expect ')' after expression.")
            return Expr.Grouping(expr)

        raise self.error(self.peek(), "Expect expression.")


    


    def match(self, *types):
        for type in types:
            if self.check(type):
                self.advance()
                return True
        return False

    def check(self, type):
        if self.isAtEnd():
            return False
        return self.peek().type == type

    def advance(self):
        if not self.isAtEnd(): 
            self.current += 1
        return self.previous()

    def isAtEnd(self):
        return self.peek().type == TokenType.EOF 

    def peek(self):
        return self.tokens[self.current]

    def previous(self):
        return self.tokens[self.current-1]

    def consume(self, type, message):
        if self.check(type):
            return self.advance()
        raise self.error(self.peek(), message)

    def error(self, token, message):
        Error.tError(token, message)
        return ParseError()

    def synchronize(self):
        self.advance()
        while not self.isAtEnd():
            if self.previous().type == TokenType.SEMICOLON:
                return

            match self.peek().type:
                case (TokenType.CLASS | TokenType.FUN | TokenType.VAR | TokenType.FOR |
                  TokenType.IF | TokenType.WHILE | TokenType.PRINT | TokenType.RETURN):
                    return
            self.advance()

    def parse(self):
        try:
            return self.expression()
        except ParseError:
            return None



class ParseError(Exception):
    pass
    



        