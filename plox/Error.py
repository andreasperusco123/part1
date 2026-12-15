# errors.py
import sys
from Token import Token
from TokenType import TokenType



had_error = False

def error(line, message):
    report(line, "", message)

def report(line, where, message):
    global had_error
    print(f"[line {line}] Error{where}: {message}", file=sys.stderr)
    had_error = True

def tError(token, message):
    if token.type==TokenType.EOF:
        report(token.line, " At end", message)
    else:
        report(token.line, f"at '{token.lexeme}' ", message)


