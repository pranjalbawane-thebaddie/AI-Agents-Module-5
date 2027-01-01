import unittest
from agent.core import Agent


class AgentTests(unittest.TestCase):

    def setUp(self):
        self.agent = Agent()

    def test_calculator_tool(self):
        result = self.agent.run("calculate 2 + 3 * 4")
        self.assertIn("14", result)

    def test_note_memory(self):
        self.agent.run("remember revise the project")
        self.assertEqual(
            self.agent.state.memory,
            ["revise the project"]
        )

    def test_unknown_request_is_safe(self):
        result = self.agent.run("launch a rocket")
        self.assertIn("Try:", result)


if __name__ == "__main__":
    unittest.main()
