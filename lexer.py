import re

KEYWORDS = {
    "int", "float", "bool", "string",
    "if", "else", "while", "for",
    "print", "input", "true", "false"
}

TOKEN_PATTERN = re.compile(
    r'(?P<SPACE>\s+)'
    r'|(?P<NUMBER>\d+(\.\d+)?)'
    r'|(?P<STRING>"[^"\n]*")'
    r'|(?P<IDENTIFIER>[a-zA-Z_][a-zA-Z0-9_]*)'
    r'|(?P<OPERATOR>==|!=|<=|>=|[+\-*/=<>])'
    r'|(?P<SEPARATOR>[();{},])'
    r'|(?P<UNKNOWN>.)'
)

def lexer(code):
    tokens = []
    errors = []

    line = 1
    column = 1

    for match in TOKEN_PATTERN.finditer(code):
        value = match.group()
        token_type = match.lastgroup

        if token_type == "SPACE":
            line += value.count("\n")
            if "\n" in value:
                column = len(value) - value.rfind("\n")
            else:
                column += len(value)
            continue

        if token_type == "UNKNOWN":
            errors.append(
                f"Lexical error: {value} at line {line}, column {column}"
            )
        else:
            if token_type == "IDENTIFIER" and value in KEYWORDS:
                token_type = "KEYWORD"

            tokens.append({
                "type": token_type,
                "value": value,
                "line": line,
                "column": column
            })

        column += len(value)

    return tokens, errors