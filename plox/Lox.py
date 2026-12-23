import sys
from Scanner import Scanner
import Error
from Parser import Parser
from AstPrinter import AstPrinter
from Interpreter import Interpreter




interpreter = Interpreter()

def runFile(path):
    with open(path, "r") as fo:
        source = fo.read()
    run(source)
    if Error.had_error:
        sys.exit(65)
    
    if Error.hadRuntimeError:
        sys.exit(70)


def run(source):
    scanner = Scanner(source)
    tokens = scanner.scanTokens()

    parser = Parser(tokens)
    expression = parser.parse()

    if Error.had_error:
        return



    interpreter.interpret(expression)

    
    





def runPrompt():
    global had_error
    while True:
        try:
            line = input("> ")
        except EOFError:   
            print()        
            break
        run(line)
        Error.had_error=False





def main():
    args = sys.argv[1:]
    if len(args) > 1:
        print("Usage: plox [script]")
        sys.exit(64)
    elif len(args) == 1:
        runFile(args[0])
    else:
        runPrompt()


if __name__ == "__main__":
    main()
