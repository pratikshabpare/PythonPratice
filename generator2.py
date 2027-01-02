def numbers():
    print("First")
    yield 10
    print("Seconf")
    yield 20
    print("Third")
    yield 30
result=numbers()
print(next(result))
print(next(result))
print(next(result))