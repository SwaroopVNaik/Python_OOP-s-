# from < filename > import < class > 
# specifically import only what is needed to save memory
from StudentClass import studentClass
from BookCLass import Book
from BookmanagementClass import BookManagement
from EmployeeClass import Employee
from MagzineClass import Magzine
from EbookClass import ebook

# Main application logic
def main():
    demo = 5  # creating an integer object and assigning the value 5

    # Declaring the variable new_student and creating an object of type studentClass 
    new_student = studentClass()  # Dynamic memory allocation

    # Access the public variables of the class and update values 
    new_student.Name = "Swaroop"
    new_student.Age = 21
    new_student.Hometown = "Bengaluru"

    # Access or invoke public methods of the class for the object new_student
    print(f"Student name is {new_student.get_name()}")
    print(f"Student age is {new_student.get_Age()}")

    # Handling NoneType ( similar to NullPointerException )
    second_student = None
    if second_student is not None:
        second_student.Name = "Sita" # Dead code, this will never be executed ( if condition does not satisfy) ! 

    # Creating another student object with constructor taking input
    second_student = studentClass("Sita", 45, "Science", "Bengaluru")
    print(f"Student name is {second_student.get_name()}")
    print(f"Student age is {second_student.get_Age()}")

    operations = BookManagement()
    book1 = Book("PCS", "Mahesh_Arali_Sir", "Coding", "1", 7, 777)
    book1.display_info()

    # Method Overloading In Python using defualt agruments in Functions! 
    book1.search("PCS", "Mahesh_Arali_Sir")
    book1.search("PCS")

    # Inheritance In Python
    Magzine1 = Magzine(100, 700, "PCS Tech", "Algorithms365", 111)
    Magzine1.display_info()

    operations.checkout_book(second_student, book1)
    operations.checkout_book(new_student, book1)
    operations.return_book(new_student, book1)

    # MultiLevel Inhertiance
    ebook_1 = ebook("pdf", "PCS_Python", "Mahesh_Sir", "Coding", 2025, 50, 101)
    ebook_1.display_info()

# Abstarct in Pyhton
def abstract_Demo():
    
    book1 = Book("PCS", "Mahesh_Arali_Sir", "Coding", "1", 7, 777)
    book1.display_info
    book1.check_out()

    Magzine_1 = Magzine(100, 700, "PCS Tech", "Algorithms365", 111)

    Magzine_1.display_info
    Magzine_1.check_out()

# Run the application
if __name__ == "__main__":
    main()