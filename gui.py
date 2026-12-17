import tkinter as tk
from tkinter import ttk, messagebox

from lexer import lexer
from parser import Parser
from semantic import SemanticAnalyzer


# COLORS
BG = "#151923"
PANEL = "#202838"
ACCENT = "#3978E8"
TEXT = "#FFFFFF"
GREEN = "#35C98A"
RED = "#F05B65"


root = tk.Tk()
root.title("MAYLANG COMPILER - L3 Compilation Project")
root.geometry("1150x750")
root.configure(bg=BG)


# TITLE
title = tk.Label(
    root,
    text="MAYLANG COMPILER",
    font=("Arial", 23, "bold"),
    bg=BG,
    fg=TEXT
)
title.pack(pady=10)

subtitle = tk.Label(
    root,
    text="L3 - COMPILATION PROJECT",
    font=("Arial", 11),
    bg=BG,
    fg="#AAB6CC"
)
subtitle.pack(pady=2)


# EDITOR LABEL
editor_label = tk.Label(
    root,
    text="SOURCE CODE EDITOR",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=TEXT
)
editor_label.pack(anchor="w", padx=20, pady=(15, 5))


# CODE EDITOR
editor_frame = tk.Frame(root, bg=PANEL)
editor_frame.pack(fill="both", padx=20, pady=5)

scrollbar = tk.Scrollbar(editor_frame)
scrollbar.pack(side="right", fill="y")

editor = tk.Text(
    editor_frame,
    height=12,
    font=("Consolas", 12),
    bg="#101722",
    fg="#E6EDF3",
    insertbackground="white",
    relief="flat",
    padx=12,
    pady=10,
    yscrollcommand=scrollbar.set
)
editor.pack(fill="both", expand=True)

scrollbar.config(command=editor.yview)


# DEFAULT EXAMPLE
example_code = """int age = 20;
float price = 15.5;
string name = "Maylang";
bool active = true;

age = age + 5;
price = price * 2;

print(age);
print(name);

if (age > 18) {
    print(price);
} else {
    print("Minor");
}

while (age < 30) {
    age = age + 1;
}
"""

editor.insert("1.0", example_code)


# BUTTONS
button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=12)


# RESULTS NOTEBOOK
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=20, pady=10)


def create_text_tab(name):
    frame = tk.Frame(notebook, bg=PANEL)
    notebook.add(frame, text=name)

    text_widget = tk.Text(
        frame,
        font=("Consolas", 10),
        bg="#101722",
        fg=TEXT,
        relief="flat",
        padx=10,
        pady=10,
        wrap="word"
    )
    text_widget.pack(fill="both", expand=True)

    return text_widget


lexical_result = create_text_tab("Lexical Analysis")
syntax_result = create_text_tab("Syntax Analysis")
semantic_result = create_text_tab("Semantic Analysis")
symbol_result = create_text_tab("Symbol Table")
error_result = create_text_tab("Errors")


def write_result(widget, content):
    widget.config(state="normal")
    widget.delete("1.0", "end")
    widget.insert("1.0", content)
    widget.config(state="disabled")


def clear_results():
    for widget in [
        lexical_result,
        syntax_result,
        semantic_result,
        symbol_result,
        error_result
    ]:
        write_result(widget, "")


def load_example():
    editor.delete("1.0", "end")
    editor.insert("1.0", example_code)
    clear_results()


def clear_all():
    editor.delete("1.0", "end")
    clear_results()


def analyze_code():
    clear_results()

    code = editor.get("1.0", "end-1c")

    if not code.strip():
        messagebox.showwarning(
            "Empty Editor",
            "Please enter a Maylang program first."
        )
        return

    # LEXICAL ANALYSIS
    tokens, lexical_errors = lexer(code)

    token_lines = []

    for token in tokens:
        token_lines.append(
            f"{token['type']:<12} "
            f"{token['value']:<15} "
            f"Line: {token['line']:<4} "
            f"Column: {token['column']}"
        )

    write_result(
        lexical_result,
        "\n".join(token_lines) if token_lines else "No tokens found."
    )

    # SYNTAX ANALYSIS
    parser = Parser(tokens)
    syntax_errors = parser.parse()

    if syntax_errors:
        write_result(syntax_result, "\n".join(syntax_errors))
    else:
        write_result(
            syntax_result,
            "Syntax analysis completed successfully.\n"
            "No syntax errors found."
        )

    # SEMANTIC ANALYSIS
    semantic_errors = []
    analyzer = SemanticAnalyzer(tokens)

    if not lexical_errors and not syntax_errors:
        semantic_errors = analyzer.analyze()

        if semantic_errors:
            write_result(
                semantic_result,
                "\n".join(semantic_errors)
            )
        else:
            write_result(
                semantic_result,
                "Semantic analysis completed successfully.\n"
                "No semantic errors found."
            )

    else:
        write_result(
            semantic_result,
            "Semantic analysis was not performed because "
            "lexical or syntax errors were found."
        )

    # SYMBOL TABLE
    if analyzer.symbols:
        symbol_lines = ["VARIABLE NAME       TYPE", "-" * 35]

        for name, var_type in analyzer.symbols.items():
            symbol_lines.append(
                f"{name:<20} {var_type}"
            )

        write_result(symbol_result, "\n".join(symbol_lines))
    else:
        write_result(symbol_result, "No declared variables.")

    # ALL ERRORS
    all_errors = (
        lexical_errors
        + syntax_errors
        + semantic_errors
    )

    if all_errors:
        write_result(error_result, "\n".join(all_errors))
        notebook.select(
            notebook.tabs()[-1]
        )
        status_label.config(
            text="Analysis completed - Errors found",
            fg=RED
        )
    else:
        write_result(
            error_result,
            "No lexical, syntax or semantic errors found."
        )
        status_label.config(
            text="Analysis completed successfully",
            fg=GREEN
        )
        messagebox.showinfo(
            "Maylang Compiler",
            "No lexical, syntax or semantic errors found!"
        )


# ANALYZE BUTTON
analyze_button = tk.Button(
    button_frame,
    text="ANALYZE PROGRAM",
    command=analyze_code,
    bg=ACCENT,
    fg="white",
    font=("Arial", 11, "bold"),
    padx=20,
    pady=9,
    relief="flat",
    cursor="hand2"
)
analyze_button.pack(side="left", padx=8)


# CLEAR BUTTON
clear_button = tk.Button(
    button_frame,
    text="CLEAR",
    command=clear_all,
    bg="#596579",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=20,
    pady=9,
    relief="flat",
    cursor="hand2"
)
clear_button.pack(side="left", padx=8)


# LOAD EXAMPLE BUTTON
example_button = tk.Button(
    button_frame,
    text="LOAD EXAMPLE",
    command=load_example,
    bg="#168B70",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=20,
    pady=9,
    relief="flat",
    cursor="hand2"
)
example_button.pack(side="left", padx=8)


# STATUS
status_label = tk.Label(
    root,
    text="Ready",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg="#AAB6CC"
)
status_label.pack(pady=5)


root.mainloop()