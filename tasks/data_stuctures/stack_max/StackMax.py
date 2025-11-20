class StackMax:
    def __init__(self):
        self.stack = []
        self.max_stack = []

    def solution(self, command: str):
        parts = command.split()
        if parts[0] == "push":
            x = int(parts[1])
            self.stack.append(x)
            if not self.max_stack:
                self.max_stack.append(x)
            else:
                self.max_stack.append(max(x, self.max_stack[-1]))
        elif parts[0] == "pop":
            if not self.stack:
                return "error"
            self.stack.pop()
            self.max_stack.pop()
        elif parts[0] == "get_max":
            return self.max_stack[-1] if self.stack else "None"