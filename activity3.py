class Bird:
    def __init__(self):
        print("Bird is ready")
    def who(self):
        print("Bird")
    def swim(self):
        print("Bird swim faster")

class penguin(Bird):
    def __init__(self):
        super().__init__()
        print("penguin  is ready")
    def who(self):
        print("penguin")
    def run(self):
        print("penguin run faster")
a = penguin()
a.who()
a.swim()
a.run()
                