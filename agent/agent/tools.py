"""Small, safe tools the agent can call."""
from datetime import datetime
import ast
import operator

_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression: str) -> str:
    """Evaluate basic arithmetic without using eval."""
    tree = ast.parse(expression, mode="eval")

    def visit(node):
        if isinstance(node, ast.Expression):
            return visit(node.body)

        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](visit(node.left), visit(node.right))

        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](visit(node.operand))

        raise ValueError("Only basic arithmetic is allowed.")

    return str(visit(tree))


def get_date() -> str:
    """Return current local date and time."""
    return datetime.now().astimezone().strftime(
        "%A, %d %B %Y, %I:%M %p %Z"
    )


def save_note(text: str, memory: list[str]) -> str:
    """Save a note in session memory."""
    memory.append(text.strip())
    return "Note saved for this session."
