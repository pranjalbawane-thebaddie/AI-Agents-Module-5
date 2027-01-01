"""Main AI Agent logic."""

from dataclasses import dataclass, field
from .tools import calculate, get_date, save_note


@dataclass
class AgentState:
    history: list = field(default_factory=list)
    memory: list = field(default_factory=list)
    tool_calls: int = 0


class Agent:

    def __init__(self):
        self.state = AgentState()

        self.tools = {
            "calculate": calculate,
            "get_date": get_date,
            "save_note": lambda text: save_note(
                text, self.state.memory
            ),
        }

    def run(self, user_text):

        self.state.history.append({
            "role": "user",
            "content": user_text
        })

        text = user_text.strip()
        lower = text.lower()

        try:
            if lower.startswith("calculate "):
                result = self.tools["calculate"](
                    text[9:].strip()
                )

            elif lower in {"date", "what is the date", "time"}:
                result = self.tools["get_date"]()

            elif lower.startswith("remember "):
                result = self.tools["save_note"](
                    text[9:].strip()
                )

            else:
                result = (
                    "Try: calculate 5 + 5, date, "
                    "or remember my task."
                )

            answer = str(result)

        except Exception as error:
            answer = f"Error: {error}"

        self.state.history.append({
            "role": "assistant",
            "content": answer
        })

        return answer
