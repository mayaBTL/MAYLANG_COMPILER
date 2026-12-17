class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0
        self.errors = []

    # Get current token
    def current_token(self):
        if self.position < len(self.tokens):
            return self.tokens[self.position]
        return None

    # Move to next token
    def advance(self):
        self.position += 1

    # Check and consume a value
    def match(self, expected):
        token = self.current_token()

        if token and token["value"] == expected:
            self.advance()
            return True

        return False

    # Report syntax error
    def error(self, message):
        token = self.current_token()

        if token:
            self.errors.append(
                f"Syntax error: {message} "
                f"at line {token['line']}, "
                f"column {token['column']}"
            )
        else:
            self.errors.append(
                f"Syntax error: {message} at end of file"
            )

    # Start parsing
    def parse(self):
        while self.current_token() is not None:
            old_position = self.position

            self.statement()

            if self.position == old_position:
                self.advance()

        return self.errors

    # Analyze statements
    def statement(self):
        token = self.current_token()

        if token is None:
            return

        value = token["value"]

        if value in ["int", "float", "string", "bool"]:
            self.declaration()

        elif value == "if":
            self.if_statement()

        elif value == "while":
            self.while_statement()

        elif value == "print":
            self.print_statement()

        elif value == "input":
            self.input_statement()

        elif token["type"] == "IDENTIFIER":
            self.assignment()

        else:
            self.error("Invalid instruction")
            self.advance()

    # Variable declaration
    def declaration(self):
        self.advance()

        if not self.match_identifier():
            self.error("Expected variable name")
            return

        if self.match("="):
            self.expression()

        if not self.match(";"):
            self.error("Expected ;")

    # Identifier
    def match_identifier(self):
        token = self.current_token()

        if token and token["type"] == "IDENTIFIER":
            self.advance()
            return True

        return False

    # Assignment
    def assignment(self):
        self.advance()

        if not self.match("="):
            self.error("Expected =")
            return

        self.expression()

        if not self.match(";"):
            self.error("Expected ;")

    # Print statement
    def print_statement(self):
        self.advance()

        if not self.match("("):
            self.error("Expected (")

        self.expression()

        if not self.match(")"):
            self.error("Expected )")

        if not self.match(";"):
            self.error("Expected ;")

    # Input statement
    def input_statement(self):
        self.advance()

        if not self.match("("):
            self.error("Expected (")

        if not self.match_identifier():
            self.error("Expected variable name")

        if not self.match(")"):
            self.error("Expected )")

        if not self.match(";"):
            self.error("Expected ;")

    # If / Else
    def if_statement(self):
        self.advance()

        if not self.match("("):
            self.error("Expected (")

        self.condition()

        if not self.match(")"):
            self.error("Expected )")

        self.block()

        if self.match("else"):
            self.block()

    # While loop
    def while_statement(self):
        self.advance()

        if not self.match("("):
            self.error("Expected (")

        self.condition()

        if not self.match(")"):
            self.error("Expected )")

        self.block()

    # Code block
    def block(self):
        if not self.match("{"):
            self.error("Expected {")
            return

        while (
            self.current_token() is not None
            and self.current_token()["value"] != "}"
        ):
            old_position = self.position

            self.statement()

            if self.position == old_position:
                self.advance()

        if not self.match("}"):
            self.error("Expected }")

    # Conditions
    def condition(self):
        self.expression()

        token = self.current_token()

        if token and token["value"] in [
            "==", "!=", "<", ">", "<=", ">="
        ]:
            self.advance()
            self.expression()
        else:
            self.error("Expected comparison operator")

    # Arithmetic expressions
    def expression(self):
        self.term()

        while self.match("+") or self.match("-"):
            self.term()

    def term(self):
        self.factor()

        while self.match("*") or self.match("/"):
            self.factor()

    # Numbers, strings, variables and parentheses
    def factor(self):
        token = self.current_token()

        if token and token["type"] in [
            "NUMBER", "STRING", "IDENTIFIER"
        ]:
            self.advance()

        elif token and token["value"] in ["true", "false"]:
            self.advance()

        elif self.match("("):
            self.expression()

            if not self.match(")"):
                self.error("Expected closing parenthesis")

        else:
            self.error("Invalid expression")

            if token and token["value"] not in [
                ";", ")", "}", "{"
            ]:
                self.advance()