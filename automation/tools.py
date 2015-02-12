class ToolRegistry:
    """A simple allowlisted tool dispatcher."""

    def __init__(self):
        self.tools = {}

    def register(self, name, function):
        if not name or not callable(function):
            raise ValueError("Invalid tool registration")

        if name in self.tools:
            raise ValueError("Tool already registered")

        self.tools[name] = function

    def call(self, name, arguments):
        if name not in self.tools:
            raise KeyError("Tool is not registered")

        if not isinstance(arguments, dict):
            raise TypeError("Arguments must be a dictionary")

        return self.tools[name](**arguments)
