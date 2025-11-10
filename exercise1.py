class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1

    def reset(self):
        self.count = 0

class StepCounter(Counter):
    def __init__(self, step=1):
        super().__init__()
        self.step = step

    def increment(self):
        self.count += self.step


c = StepCounter(step=3)
for _ in range(4):
    c.increment()
print(c.count) 
# Output: 12