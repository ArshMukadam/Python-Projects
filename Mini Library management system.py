print("********Welcome to the Library********")
class Library:
    def __init__(self):
        self.NoBooks=0
        self.Books=[]
    def addbook(self,books):
        self.Books.append(books)
        self.NoBooks=len(self.Books)
    def showinfo(self):
        print(f"\nThe library has total {self.NoBooks} books. \nThe name of the books are:\n")
        for book in self.Books:
            print(book)
li=Library()
li.addbook("Fundamentals of C")
li.addbook("Fundamentals of C++")
li.addbook("Fundamentals of Python")
li.addbook("Fundamentals of Html/Css")
li.addbook("Fundamentals of JavaScript")
li.showinfo()
print("\nThank You!!!")