"""FRL Lang 1.0 - a tiny language for CMDSFRL.

Use it from the CMDSFRL menu, or run a script directly:
    python frl_lang.py myscript.frl
"""
import ast
import operator
import os
import sys

VERSION = "1.0"

# Math operators FRL Lang allows (no eval(), so nothing unsafe can run)
OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
}

HELP = """Commands:
  write <value>          show text, a variable, or a calculation
  set <name> = <value>   save a value   (set age = 15)
  ask <name>             type a value into a variable
  repeat <n> <command>   run a command n times
  vars                   list your variables
  run <file.frl>         run a script file
  clear                  clear the screen
  help                   show this list
  ext                    leave FRL Lang
Text goes in quotes: write "Hello World!"
Lines starting with # are comments."""


def calc(expr, variables):
    """Safely evaluate a number/variable expression like  age + 1 * 2."""
    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.Name):
            if node.id in variables:
                return variables[node.id]
            raise ValueError(f"Unknown variable '{node.id}'")
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](walk(node.left), walk(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
            return OPS[type(node.op)](walk(node.operand))
        raise ValueError("I don't understand that")
    try:
        return walk(ast.parse(expr, mode="eval"))
    except SyntaxError:
        raise ValueError("I don't understand that")
    except ZeroDivisionError:
        raise ValueError("Can't divide by zero")
    except TypeError:
        raise ValueError("Can't mix text and numbers like that")


def value(text, variables):
    """Return a string (if quoted) or the result of a calculation/variable."""
    text = text.strip()
    if not text:
        raise ValueError("Missing a value")
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        return text[1:-1]
    return calc(text, variables)


def show(v):
    """Print 6.0 as 6."""
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)


def run_file(path, variables):
    try:
        with open(os.path.expanduser(path), encoding="utf-8") as f:
            lines = f.read().splitlines()
    except (OSError, UnicodeDecodeError):
        raise ValueError(f"Can't open '{path}'")
    for number, line in enumerate(lines, 1):
        try:
            if not execute(line, variables, in_script=True):
                return False
        except ValueError as e:
            raise ValueError(f"line {number}: {e}")
    return True


def execute(line, variables, in_script=False):
    """Run one line. Returns False when FRL Lang should stop."""
    line = line.strip()
    if not line or line.startswith("#"):
        return True
    word, _, rest = line.partition(" ")
    rest = rest.strip()

    if word in ("ext", "exit"):
        print("Leaving FRL Lang...")
        return False
    elif word == "write":
        print(show(value(rest, variables)))
    elif word == "set":
        name, eq, expr = rest.partition("=")
        name = name.strip()
        if not eq or not name.isidentifier():
            raise ValueError("Use:  set name = value")
        variables[name] = value(expr, variables)
    elif word == "ask":
        if not rest.isidentifier():
            raise ValueError("Use:  ask name")
        answer = input(f"{rest} = ")
        try:
            variables[rest] = float(answer) if "." in answer else int(answer)
        except ValueError:
            variables[rest] = answer
    elif word == "repeat":
        count, _, command = rest.partition(" ")
        if not count.isdigit() or not command.strip():
            raise ValueError("Use:  repeat 3 write \"hi\"")
        for _ in range(min(int(count), 1000)):
            if not execute(command, variables, in_script):
                return False
    elif word == "vars":
        if not variables:
            print("(no variables yet)")
        for name, v in variables.items():
            print(f"{name} = {show(v)}")
    elif word == "run":
        if in_script:
            raise ValueError("'run' can't be used inside a script")
        return run_file(rest, variables)
    elif word == "clear":
        os.system("clear")
    elif word == "help":
        print(HELP)
    else:
        print("Unknown command! Type 'help' to see the list.")
    return True


def run():
    print(f"=== FRL LANG {VERSION} ===")
    print("created by Athariz21 | type 'help' for commands, 'ext' to leave")
    variables = {}
    while True:
        try:
            line = input("FRL > ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        try:
            if not execute(line, variables):
                break
        except ValueError as e:
            print("Error:", e)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            run_file(sys.argv[1], {})
        except ValueError as e:
            print("Error:", e)
    else:
        run()
