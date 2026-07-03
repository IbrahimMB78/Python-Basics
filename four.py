def greet(name):
    print(f'Hello, {name}, welcome!')

greet('Ibrahim')

def add(a,b):
    return a+b

result = add(10,8)
print(f'sum is {result}')

def print_movies(movies):
    for index, movie in enumerate(movies,1):
        print(f"{index}. {movie}")
    
my_movies = ['The Matrix', 'Inception', 'Interstellar']
print_movies(my_movies)

def calculator(a, b, operation):
    if operation == 'add':
        return a+b
    elif operation == 'subtract':
        return a-b
    elif operation == 'multiply':
        return a*b
    elif operation == 'divide':
        if b != 0:
            return a/b
        else:
            return "Error: Division by zero is not allowed."
    else:
        return "Error: Invalid operation. Please choose 'add', 'subtract', 'multiply', or 'divide'."
print(calculator(10, 5, 'add'))        
print(calculator(10, 5, 'subtract'))
print(calculator(10, 5, 'multiply'))
print(calculator(10, 5, 'divide'))
print(calculator(10, 0, 'divide'))
print(calculator(10, 5, 'modulus'))

person = {
"name" :"Ibrahim",
"age" : 21,
"city":"Chennai"
}
print(person["name"])
print(person["age"])
print(person["city"])

result = {
"student" : "Ibrahim",
"math" : 85,
"science" : 90,
"english" : 75,
}
print(result["student"])
print(result["math"])
print(result["science"])
print(result["english"])
average =round((result["math"]+result["science"]+result["english"])/3,2)   
print(f'Average: {average}')