import sys


#py tool/generateAst.py plox

args=sys.argv[1:]

def main(args):
    if len(args) != 1:
        print("Usage: generate AST", file=sys.stderr)
        SystemExit(64)

    outputDir = args[0]
    defineAst(outputDir, "Expr", ["Binary   : self, left, operator, right", 
                                  "Grouping : self, Expression",
                                  "Literal  : self, value",
                                  "Unary    : self, operator, right",
                                  "Ternary  : self, condition, ifTrue, ifFalse"])







def defineAst(outputDir, baseName, types):
    
    path = outputDir + "/" + baseName + ".py"

    with open(path, "w", encoding="UTF=8") as fo:
        fo.write("class " + baseName + ":\n")
        fo.write("\tpass\n\n\n")
        for type in types:
            className = type.split(":")[0].strip()
            fields = type.split(":")[1].strip()
            defineType(fo, baseName, className, fields)
    





def defineType(fo, baseName, className, fieldlist):
    fo.write(f"class {className}({baseName}):\n")
    fo.write(f"\tdef __init__({fieldlist}):\n")
    
    fields = fieldlist.split(", ")
    for field in fields[1:]:
        fo.write(f"\t\tself.{field}={field}\n")
    fo.write("\n")


    fo.write("\tdef accept(self, visitor):\n")
    fo.write(f"\t\treturn visitor.visit{className}Expr(self)\n")

    
    fo.write("\n\n")

    


if __name__ == "__main__":
    main(args)
