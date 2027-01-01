"""Tools used by the Mini AI Agent."""

import ast
import operator
from datetime import datetime


def calculate(expression):
    """Safely calculate basic arithmetic expressions."""

    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    def evaluate(node):
        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return node.value
            raise ValueError("Invalid number")

        if isinstance(node, ast.BinOp):
            op = operators.get(type(node.op))
            if op is None:
                raise ValueError("Unsupported operator")

            if isinstance(node.op, ast.Pow):
                if abs(evaluate(node.right)) > 10:
                    raise ValueError("Power too large")

            return op(evaluate(node.left), evaluate(node.right))

        if isinstance(node, ast.UnaryOp):
            op = operators.get(type(node.op))
            if op is None:
                raise ValueError("Unsupported operator")
            return op(evaluate(node.operand))

        raise ValueError("Invalid expression")

    tree = ast.parse(expression, mode="eval")
    return evaluate(tree.body)


def get_date():
    """Return current local date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def save_note(note, memory):
    """Save a note in agent memory."""
    memory.append(note)
    return f"Note saved: {note}"
