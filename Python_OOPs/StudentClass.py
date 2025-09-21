class studentClass:
    # Static variable to count the number of students 
    Count = 0

    # __init__ : -> Is a special method in Python known as a ( constructor )

    # self : -> means this " object " (it lets each object to store its own data )
    # ByDefault agruments are None -> when arguments are passed, Register student
    def __init__(self, name = None, age = None, course = None, hometown = None):

        # Initializing Public and Private attributes
        self.Name = name  # public attribute
        self.Age = age    # public attribute
        self.__Course = course # Private attribute
        self.__ID = None # Private attribute 
        self.Hometown = hometown # public attribute 
    
        # if all the agruments passed, register the student
        if name and age and course and hometown:
            self.register

    # Getters for the attributes 
    def get_name(self):
        return self.Name
    
    def get_Age(self):
        return self.Age
    
    def get_course(self):
        return self.__Course
    
    def get_ID(self):
        return self.__ID
    
    def get_hometown(self):
        return self._Hometown
    
    # Register the student and return ID
    def register(self):
        studentClass.count += 1
        self.__ID = studentClass.count
        return self.__ID

    # Private method to update the name
    def __update_name(self, name):
        self.Name = name

    # Protected method to update the Age 
    def _update_age(self, age):
        self.Age = age