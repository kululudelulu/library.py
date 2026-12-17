class Books:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __init__(self, borrow):
        self.borrow = borrow

    def __init__(self, Return):
        self.Return = Return

object1 = Books("Harry Potter" )
object2 = Books( "Percy Jackson")
object3 = Books("diary of a wimpy kid")
object_borrowing = False
borrowing = input("borrow a book HP , PJ , DOAWK")

if borrowing == "HP":

    object3.borrow == True
    print("DOWAK is now borrowed")

print("return your book now")
if object1.borrow == True:
    print("now returning book")
    object1.borrow == False
    object1.Return == True
elif object2.borrow == True:
    print("now returning book")
    object2.borrow == False
    object2.Return == True
elif object3.borrow == True:
    print("now returning book")
    object3.borrow == False
    object3.Return == True
