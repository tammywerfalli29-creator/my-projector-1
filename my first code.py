 
def sayhello():
    print("hello")


def my_decorator(func):
    def wrapper() :
        print("before")   
        func()
        print("after")
        return wrapper
    sayhello=my_decorator(sayhello)

    sayhello() 

