from Library_itemClass import LibraryItem

#Class inherit -> 👇 !!
class Book(LibraryItem):
    def __init__(self, book_title : str, book_author : str, book_category :str, book_id :str, count :int, id : int):
        # super() ->is a built-in pyhton function used is OOp's to refer parent Class 
        super().__init__(count, id)
        # Private attributes
        self.__title = book_title
        self.__author = book_author
        self.__category = book_category
        self.__id = book_id

    # Method to print book details
    def print_book_details(self):
        print(self.__title)
        print(self.__author)
        print(self.__category)
        print(self.__id)

    # Getter for the attribute
    def get_title(self):
        return self.__title
    
    def get_author(self):
        return self.__author 
    
    def get_category(self):
        return self.__category
    
    def get_ID(self):
        return self.__id 
    
# Method Overloading 

def get_title(self):
    return self.__tile  #private

def search(self, title : str, author = None):
    if author:
        print(f"Searching by title and author : {title}, {author}")
    else:
        print("Searching by title {title}")

    def check_out(self):
        print("Invoking checkout from the child class Book")