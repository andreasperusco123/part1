import sys

def main(args):
    if len(args) != 1:
        print("Usage: generate AST", file=sys.stderr)
        SystemExit(64)

    outputDir = args[0]
    defineAst(outputDir, "Expr", ["Binary   : Expr left, Token operator, Expr right", 
                                  "Grouping : Expr Expression",
                                  "Literal  : Object value",
                                  "Unary    : Token operator, Expr right"])







def defineAst(outputDir, baseName, types):
    path = outputDir + "/" + baseName + ".py"
    with open(path, "w", encoding="UTF=8") as fo:
        print("abstract class " + baseName + "{")
        for type in types:
            className = type.split(":")[0].strip()
            fields = type.split(":")[1].strip()
            defineType(path, baseName, className, fields)

        print("}")



def defineType(path, baseName, className, fields):
    with open(path, "w", encoding = "UTF=8") as fo:
        print(" )






if __name__ == "__main__":
    main()
