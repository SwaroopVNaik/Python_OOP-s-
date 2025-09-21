# we need this module to create abstract class in Python !
from abc import ABC , abstractmethod

#Parent Class --Converted--> abstarct_Class
class LibraryItem(ABC):
     # Constructor
    def __init__(self, count :int, id : int):
        self.count = count
        self.id = id

    def display_info(self):
        print(f"Count : {self.count}")
        print(f"id : {self.id}")
    
    @abstractmethod
    def check_out(self):
        pass