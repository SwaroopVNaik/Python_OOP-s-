class myList:
    def __init__(self):
        self.list = [] 

    def add_element(self, item):
        self.list.append(item)

    def remove(self, item):
        self.list.remove(item)

    def print_list(self):
        print(self.list)