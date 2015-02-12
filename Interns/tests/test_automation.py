import unittest

from automation.workflow import WorkflowRunner, WorkflowStep
from automation.tools import ToolRegistry


class AutomationTests(unittest.TestCase):
    def test_workflow(self):
        runner = WorkflowRunner([
            WorkflowStep(
                "double",
                lambda context: context["value"] * 2
            )
        ])

        result = runner.run({"value": 5})

        self.assertEqual(
            result["context"]["double"],
            10
        )

    def test_unknown_tool(self):
        registry = ToolRegistry()

        with self.assertRaises(KeyError):
            registry.call("unknown", {})


if __name__ == "__main__":
    unittest.main()
