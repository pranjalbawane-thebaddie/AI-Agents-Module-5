# Mini AI Agent — Module 5

A small, runnable Python project demonstrating the core workflow of an AI agent:
**understand task → decide action → use tool → process result → respond**.

## Features
- Routes supported requests to registered tools.
- Uses a calculator with a restricted arithmetic parser (not `eval`).
- Retrieves the computer's local date and time.
- Saves notes in session memory.
- Maintains conversation history and tool-call state.
- Includes basic guardrails: allow-listed tools, input restrictions, and a tool-call cap.

## Requirements
- Python 3.10 or newer
- No third-party packages or API key required

## Run
```bash
python main.py
```

Example:
```text
You: calculate 12 * (4 + 3)
Agent: Tool used: calculate. Result: 84

You: remember submit my assignment
Agent: Tool used: save_note. Result: Note saved for this session.
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## How the agent works
1. **Understand task:** `understand_task()` classifies the user's request.
2. **Decide action:** it chooses a registered tool or a normal help response.
3. **Use tool:** it calls only an allow-listed function.
4. **Process result:** it catches tool errors and formats the result.
5. **Respond:** it returns a readable answer and stores the interaction in history.

## Concepts demonstrated
- **Chatbot vs. agent:** a basic chatbot mainly responds with text; this agent can choose and execute tools.
- **State management:** `AgentState` stores history, session memory, and tool-call count.
- **Function/tool calling:** the agent maps requests to Python functions.
- **Memory:** notes persist during the current program session only.
- **Safety and limitations:** tools are allow-listed and calculator syntax is restricted. This is a learning demo, not a production agent. It does not connect to an LLM, external APIs, or databases; routing is rule-based. Restarting the program clears memory.

## Suggested next improvements
- Connect an LLM provider for natural-language planning.
- Add authenticated APIs and a database for persistent memory.
- Add approval steps before tools that change external systems.
- Add logging, rate limits, and stronger input/output validation.

## Repository contents
```text
.
├── agent/
│   ├── __init__.py
│   ├── core.py
│   └── tools.py
├── tests/
│   └── test_agent.py
├── main.py
└── README.md
```

## License
This project is provided for educational use. Add a license file if you choose a license for public reuse.
