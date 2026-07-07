                                #NORMAL WAY OF WRITING DECORATOR
def greeting():
    return "Hello, welcome to the Python decorator lesson!"
def uppercase_decorator(function):
    def wrapper():
        original=function()
        modified=original.upper()
        return modified
    return wrapper

g=uppercase_decorator(greeting)
print(g())  # Output: "HELLO, WELCOME TO THE PYTHON DECOR

#        Using the @ symbol to apply the decorator

def uppercase_decorator(function):
    def wrapper():
        original=function()
        modified=original.upper()
        return modified
    return wrapper

@uppercase_decorator
def greeting():
    return "Hello, welcome to the Python decorator lesson!"
print(greeting())  # Output: "HELLO, WELCOME TO THE PYTHON DECORATOR LESSON!"


# APPLYING MULTIPLE DECORATORS TO A FUNCTION



def split_string_decorator(function):
    def wrapper():
        original=function()
        modified=original.split()
        return modified
    return wrapper
def uppercase_decorator(function):
    def wrapper():
        original=function()
        modified=original.upper()
        return modified
    return wrapper

#decorators are applied from the innermost to the outermost. In this case, the split_string_decorator is applied first, followed by the uppercase_decorator.
@split_string_decorator
@uppercase_decorator
def greeting():
    return "Hello, welcome to the Python decorator lesson!"
print(greeting())  # Output: ['HELLO,', 'WELCOME', 'TO', 'THE', 'PYTHON', 'DECORATOR', 'LESSON!']

# ACCEPTING PARAMETERS IN DECORATORS
def decorator_with_parameters(function):
    def wrapper_accepting_para(para1,para2,para3):
        function(para1,para2,para3)
        print("I live in "+para1+" and my name is "+para2+" and I am "+para3+" years old.")
    return wrapper_accepting_para

@decorator_with_parameters
def display_info(name, country, age):
    print("I am "+name+" from "+country+" and I am "+age+" years old.")
x=display_info("Fatema", "India", "20")
print(x)  # Output: I am Fatema from India and I am 20 years old. I live in India and my name is Fatema and I am 20 years old.
