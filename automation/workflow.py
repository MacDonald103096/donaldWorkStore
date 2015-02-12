class WorkflowStep:
    def __init__(self, name, handler):
        if not name:
            raise ValueError("Step name is required")

        if not callable(handler):
            raise ValueError("Handler must be callable")

        self.name = name
        self.handler = handler


class WorkflowRunner:
    def __init__(self, steps=None):
        self.steps = list(steps or [])

    def add_step(self, step):
        self.steps.append(step)

    def run(self, context):
        current = dict(context)
        results = []

        for step in self.steps:
            result = step.handler(current)

            results.append({
                "step": step.name,
                "result": result
            })

            current[step.name] = result

        return {
            "context": current,
            "steps": results
        }
