def decorator(func):
    def wrapper(**kwargs):
        print("Before")
        func(**kwargs)
        print("After")
    return wrapper
@decorator
def greet(name,city):
    print(name,city)
greet(name="Pratiksha",city="Pune")