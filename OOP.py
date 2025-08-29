
# Assignment 1:  Class of my choice - The Book


print("---  Activity 1: The Book Classes ---")

# The base class representing a physical book.
class Book:
    """
    The constructor initializes a new Book object with its properties.
    In Python, the constructor is the __init__ method.
    """
    def __init__(self, title, author, pages, genre):
        self.title = title
        self.author = author
        self.pages = pages
        self.genre = genre

    def get_summary(self):

        return f'"{self.title}" by {self.author} is a {self.genre} book with {self.pages} pages.'

# The Ebook class inherits from the Book class.

class Ebook(Book):
    
    def __init__(self, title, author, pages, genre, file_size):
        # 'super()' calls the constructor of the parent class (Book)
        super().__init__(title, author, pages, genre)
        # Add the new attribute specific to Ebook
        self.file_size = file_size

    def get_summary(self):
        
        book_summary = super().get_summary()
        return f"{book_summary} The ebook file size is {self.file_size}MB."

# --- Creating instances (objects) of our classes ---

# Instance of a physical Book
physical_book = Book("Things Fall Apart", "Chinua Achebe", 209, "Historical Fiction")
print(physical_book.get_summary())

# Create an instance of an Ebook
digital_book = Ebook("The River and the Source", "Margaret Ogola", 420, "Saga", 5.2)
print(digital_book.get_summary())



# Activity 2: Polymorphism Challenge!

# Polymorphism using different animal classes
# Each have their own unique implementation of a `move()` method.

print("\n---  Activity 2: Kenyan Animals Polymorphism ---")

# A general base class for an Animal.
class Animal:
    def __init__(self, name):
        self.name = name

    # A generic move method that subclasses should override.
    def move(self):
        print(f"{self.name} is moving.")

# Lion class inheriting from Animal
class Lion(Animal):
    def __init__(self):
        super().__init__("Lion")

    # Lion's specific implementation of move()
    def move(self):
        print("The lion stalks majestically through the savanna. 🦁")

# Elephant class inheriting from Animal
class Elephant(Animal):
    def __init__(self):
        super().__init__("Elephant")

    # Elephant's specific implementation of move()
    def move(self):
        print("The elephant ambles powerfully, shaking the ground. 🐘")

# Cheetah class inheriting from Animal
class Cheetah(Animal):
    def __init__(self):
        super().__init__("Cheetah")

    # Cheetah's specific implementation of move()
    def move(self):
        print("The cheetah sprints across the plains at incredible speed! 🐆")

# Giraffe class inheriting from Animal
class Giraffe(Animal):
    def __init__(self):
        super().__init__("Giraffe")

    # Giraffe's specific implementation of move()
    def move(self):
        print("The giraffe walks gracefully with its long strides. 🦒")

# --- Demonstrating Polymorphism ---

# Create a list containing different types of animal objects.
kenyan_wildlife = [
    Lion(),
    Elephant(),
    Cheetah(),
    Giraffe()
]

print("A tour of the Maasai Mara:")
for animal in kenyan_wildlife:
    animal.move()
print("What a magnificent display of Kenya's wildlife!")