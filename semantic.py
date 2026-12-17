class SemanticAnalyzer:

    TYPES = ["int", "float", "string", "bool"]

    def __init__(self, tokens):
        self.tokens = tokens
        self.symbols = {}
        self.errors = []

    def add_error(self, message, token=None):
        if token:
            line = token.get("line", "?")
            column = token.get("column", "?")
            error = (
                f"Semantic error: {message} "
                f"at line {line}, column {column}"
            )
        else:
            error = f"Semantic error: {message}"

        if error not in self.errors:
            self.errors.append(error)

    def get_expression_type(self, expression):
        types = []
        operators = []

        for token in expression:
            value = token["value"]

            if token["type"] == "NUMBER":
                if "." in value:
                    types.append("float")
                else:
                    types.append("int")

            elif token["type"] == "STRING":
                types.append("string")

            elif value in ["true", "false"]:
                types.append("bool")

            elif token["type"] == "IDENTIFIER":
                if value not in self.symbols:
                    self.add_error(
                        f"Variable '{value}' is not declared",
                        token
                    )
                else:
                    types.append(self.symbols[value])

            elif value in ["+", "-", "*", "/"]:
                operators.append(value)

        if not types:
            return None

        if operators:
            if any(t not in ["int", "float"] for t in types):
                self.add_error("Invalid arithmetic operation")
                return None

            if "float" in types or "/" in operators:
                return "float"

            return "int"

        if len(set(types)) > 1:
            self.add_error("Incompatible types in expression")
            return None

        return types[0]

    def check_assignment(self, expected, actual, name, token=None):
        if actual is None:
            return

        if expected == actual:
            return

        if expected == "float" and actual == "int":
            return

        self.add_error(
            f"Cannot assign {actual} to {expected} variable '{name}'",
            token
        )

    def analyze(self):
        i = 0

        while i < len(self.tokens):
            token = self.tokens[i]
            value = token["value"]

            # Variable declaration
            if value in self.TYPES:

                if i + 1 >= len(self.tokens):
                    self.add_error("Expected variable name", token)
                    break

                name_token = self.tokens[i + 1]

                if name_token["type"] != "IDENTIFIER":
                    self.add_error("Expected variable name", name_token)
                    i += 1
                    continue

                name = name_token["value"]
                var_type = value

                if name in self.symbols:
                    self.add_error(
                        f"Variable '{name}' already declared",
                        name_token
                    )
                else:
                    self.symbols[name] = var_type

                i += 2

                if i < len(self.tokens) and self.tokens[i]["value"] == "=":
                    i += 1
                    expression = []

                    while (
                        i < len(self.tokens)
                        and self.tokens[i]["value"] != ";"
                    ):
                        expression.append(self.tokens[i])
                        i += 1

                    actual_type = self.get_expression_type(expression)

                    self.check_assignment(
                        var_type, actual_type, name, name_token
                    )

                continue

            # Assignment
            elif (
                token["type"] == "IDENTIFIER"
                and i + 1 < len(self.tokens)
                and self.tokens[i + 1]["value"] == "="
            ):
                name = value

                if name not in self.symbols:
                    self.add_error(
                        f"Variable '{name}' is not declared",
                        token
                    )

                i += 2
                expression = []

                while (
                    i < len(self.tokens)
                    and self.tokens[i]["value"] != ";"
                ):
                    expression.append(self.tokens[i])
                    i += 1

                actual_type = self.get_expression_type(expression)

                if name in self.symbols:
                    self.check_assignment(
                        self.symbols[name],
                        actual_type,
                        name,
                        token
                    )

                continue

            # Check variable usage
            elif token["type"] == "IDENTIFIER":
                if value not in self.symbols:
                    self.add_error(
                        f"Variable '{value}' is not declared",
                        token
                    )

            i += 1

        return self.errors