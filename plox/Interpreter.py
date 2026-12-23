
from Expr import Binary, Grouping, Literal, Unary
from Token import Token
from TokenType import TokenType
import Error

class Interpreter:

    def interpret(self, expression):
        try:
            value = self.evaluate(expression)
            print(self.stringify(value))
        except Error.LoxRuntimeError as error:
            Error.runtimeError(error)
               
            

    def visitLiteralExpr(self, expr):
        return expr.value

    def visitGroupingExpr(self, expr):
        return self.evaluate(expr.Expression)

    def evaluate(self, expr):
        return expr.accept(self)


    def visitUnaryExpr(self, expr):
        right = self.evaluate(expr.right)

        op = expr.operator.type
        match op:
            case TokenType.MINUS:
                self.checkNumberOperand(expr.operator, right)
                return float(right * -1)
            case TokenType.BANG:
                return not self.isTruthy(right)


        return None

    def visitBinaryExpr(self, expr):
        left = self.evaluate(expr.left)
        right = self.evaluate(expr.right)

        op = expr.operator.type

        match op:
            case TokenType.MINUS:
                            self.checkNumberOperands(expr.operator, left, right)
                            return float(left) - float(right)
            case TokenType.SLASH:
                            self.checkNumberOperands(expr.operator, left, right)
                            if float(right)==0:
                                  raise Error.LoxRuntimeError(expr.operator, "Cannot Divide by 0")
                            return float(left) / float(right)
            case TokenType.STAR:
                            self.checkNumberOperands(expr.operator, left, right)
                            return float(left) * float(right)
            case TokenType.PLUS:
                    if isinstance(left, float) and isinstance(right, float):
                          return float(left)+ float(right)
                    if isinstance(left, str) and isinstance(right, str):
                          return str(left) + str(right)
                    raise Error.LoxRuntimeError(expr.operator, "Operands must be 2 numbers or 2 strings")
            case TokenType.GREATER:
                    self.checkNumberOperands(expr.operator, left, right)
                    return float(left)>float(right)
            case TokenType.GREATER_EQUAL:
                    self.checkNumberOperands(expr.operator, left, right)
                    return float(left)>=float(right)
            case TokenType.LESS:
                    self.checkNumberOperands(expr.operator, left, right)
                    return float(left)<float(right)
            case TokenType.LESS_EQUAL:
                    self.checkNumberOperands(expr.operator, left, right)
                    return float(left)<=float(right)
            case TokenType.BANG_EQUAL:
                    self.checkNumberOperands(expr.operator, left, right)
                    return not self.isEqual(left, right)
            case TokenType.EQUAL_EQUAL:
                    self.checkNumberOperands(expr.operator, left, right)
                    return self.isEqual(left, right)



            

    def isTruthy(self, object):
        if not object:
            return None
        if isinstance(object, bool):
            return bool(object)
        return True
    def isEqual(self, a, b):
           if not a and not b:
                  return True
           if not a:
                  return False
           return a == b

    def checkNumberOperand(self, operator, operand):
           if isinstance(operand, float):
                  return 
           raise Error.LoxRuntimeError(operator,"Operand must be a number.")

    def checkNumberOperands(self, operator, left, right):
           if isinstance(left, float) and isinstance(right, float):
                  return
           raise Error.LoxRuntimeError(operator, "Operands must be numbers.")


    def stringify(self, object):
           if object == None:
                  return "nil"
           if isinstance(object, float):
                text = str(object)
                if text[-2:] == ".0":
                    text = text[0:len(text)-2]
                return text
           return str(object) 