from BookCLass import Book

class ebook(Book):

    def __init__(self, file_format, book_title : str, book_author : str, book_category :str, book_id :str, count :int, id : int):
        super().__init__(book_title, book_author, book_category, book_id, count, id)
        self.file_format = file_format

    def display_info(self):
        super().display_info()
        print(f" File Format : {self.file_format}")