
    
def decorator(func):#deco fun

    def wrapper():#original function here
        print("Starting...")
        func()
        print("Finished...")

    return wrapper
# # one way of calling
# greet = decorator(greet)
# greet()
@decorator
def greet():
    print("Hello")#original fun
    
greet()
