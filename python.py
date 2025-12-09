print("Завдання 1")
def addNumbers(firstNumber: int, secondNumber: int) -> int:
    return firstNumber + secondNumber

print(addNumbers(2, 3))

print("")
print("Завдання 2")
def createSequenceGenerator(startValue: int, stepValue: int):
    currentValue = startValue

    def getNext():
        nonlocal currentValue
        result = currentValue
        currentValue += stepValue
        return result

    return getNext

gen = createSequenceGenerator(7, 13)

print(gen())  
print(gen())  
print(gen())  
print(gen())  
print(gen())  
print(gen()) 


print("")
print("Завдання 3")
def logCall(func):
    def wrapper(*args, **kwargs):
        print(f"Функція називається {func.__name__} з аргументами={args}, кваргс={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} повертає {result}")
        return result
    return wrapper

@logCall
def addNumbers(firstNumber: int, secondNumber: int):
    return firstNumber + secondNumber

addNumbers(5, 7)


print("")
print("Завдання 4")
def countCalls(func):
    callCount = 0  

    def wrapper(*args, **kwargs):
        nonlocal callCount
        callCount += 1
        print(f"{func.__name__} викликана {callCount} раз")
        return callCount 

    return wrapper

@countCalls
def greet(name):
    print(f"Hello, {name}!")

print(greet("Макс")) 
print(greet("Денис"))   
print(greet("Ярік"))   
print(greet("Вадим"))   


print("")
print("Завдання 5")
import time

def timer(func):
    def wrapper(*args, **kwargs):
        startTime = time.time()
        result = func(*args, **kwargs)
        endTime = time.time()
        print(f"Час виконання: {endTime - startTime} секунд")
        return result
    return wrapper

@timer
def someFunc():
    for _ in range(1000000):
        pass

someFunc()


print("")
print("Завдання 6")


print("")
print("Завдання 7")
def increaseNumbers(numbersList: list[int]) -> list[int]:
    resultList = []
    for numberItem in numbersList:
        resultList.append(numberItem + 1)
    return resultList


print(increaseNumbers([1, 2, 3]))  


print("")
print("Завдання 8")
def getStringLength(inputString: str) -> int:
    return len(inputString)

print(getStringLength("Hello World!"))  