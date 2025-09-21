from Library_itemClass import LibraryItem

class Magzine(LibraryItem):
    # Constructor
    def __init__(self, count : int, id : int, name : str, Publisher : str , issuenumber : int):
        super().__init__(count, id) # No need of declaring self as super() handles it automatically

        self.name = name
        self.Publisher = Publisher
        self.issuenumber = issuenumber
    
    def display_info(self):
        super().display_info()
        print(f"Isuue Number : {self.issuenumber}")

    def check_out(self):
        return super().check_out()