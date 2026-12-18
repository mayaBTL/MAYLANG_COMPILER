from lexer import lexer
from parser import Parser
from semantic import SemanticAnalyzer


code = """
int age = 20
if (age > 5 {
    print(age);
}
while age < 10) {
    age = age + 1;
}
"""
# LEXICAL ANALYSIS
tokens, lexical_errors = lexer(code)

print("===== LEXICAL ANALYSIS =====")

for token in tokens:
    print(token)

if lexical_errors:
    print("\nLEXICAL ERRORS:")
    for error in lexical_errors:
        print(error)
else:
    print("\nNo lexical errors found!")

# SYNTAX ANALYSIS
print("\n===== SYNTAX ANALYSIS =====")

if lexical_errors:
    print("Syntax analysis skipped.")
else:
    parser = Parser(tokens)
    syntax_errors = parser.parse()

    if syntax_errors:
        for error in syntax_errors:
            print(error)
    else:
        print("Syntax is correct!")

# SEMANTIC ANALYSIS
print("\n===== SEMANTIC ANALYSIS =====")

if lexical_errors or syntax_errors:
    print("Semantic analysis skipped.")
else:
    semantic = SemanticAnalyzer(tokens)
    semantic_errors = semantic.analyze()

    if semantic_errors:
        for error in semantic_errors:
            print(error)
    else:
        print("Semantic analysis is correct!")

    print("\n===== SYMBOL TABLE =====")
    for name, var_type in semantic.symbols.items():
        print(name, ":", var_type)