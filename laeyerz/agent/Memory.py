class Memory(Node):

    def __init__(self, name, config):
        super().__init__(name)

        self.name = name
        self.config = config
        self.memory = {}


    def setup(self):
        self.memory = []

    def add_memory(self, key, value):
        self.memory[key] = value

    def search(self):
        return self.memory