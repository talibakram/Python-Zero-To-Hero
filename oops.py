# OOPS : (Object Orientied Programming System)is a programming paradigm based on the concept of "Objects", which can contain data (attributes) and code (methods)

# 1. Classes: a class is like blueprint or tamplete for creating objects.

# SYNTAX : a class is also created with a basic keyword class and a name infront of it.

""" "class Car:
brand = "Toyota"  # Attribute

def hello():     # Method
    print("Toyota is brand of cars")"""


""""class Factory:
    a = 12  # Attribute

    def hello():   # Method
        print("Hello how are you")"""


""""class Factory:
    a = 12  # Attribute

    def hello(self):  # Method
        print("Hello how are you")

    print(
        "i am talib akram and i am learning oops in python!"
    )  # open statement, it will be printed any way


print(Factory().a)  # Calling "Factory class" for printing 'a'

Factory().hello()  # again calling "Factory class" for printing 'hello' function"""


""""class Animal:
    type = "Cat"        # Attribute

    def sound(self):    # Method
        print("Meow!") 

# Directly accessing attribute and method using class

print(Animal().type)    # Access Attribute

Animal().sound()        # call method"""


# 2. 'Objects':
#  A thing created from a class that contains data and behavior.
# an object is a real instance of a class that stores data and can perform actions.
# an object has all the powers related to the class

""""class Factory:
    a = 12  # Attribute

    def hello(self):  # Method
        print("Hello how are you")

    print("i am talib akram and i am learning oops in python!")


obj = Factory() # 'obj' is now an OBJECT
print(obj.a)    # accessing attribute 'a' directly through object 'obj'

obj.hello()"""  # accessing method 'hello()' directly through object 'obj'

# you can create multiple objects

""""class Factory:
    a = 12  # Attribute

    def hello(self):  # Method
        print("Hello how are you")

    

# These four objects have all the power related to class
obj = Factory()
obj2 = Factory()
obj3 = Factory()
obj4 = Factory() """


# 3. 'Constructor': A constructor is a method that runs automatically when we call a class
# and this constructor function will target the objects location
# to target the objects location we use 'self' keyword


"""class Factory:
    def __init__(self, material, zips, pockets):  # three parameters
        print(self)         #it will print the location of campus and reebok
        self.material = material
        self.zips = zips
        self.pockets = pockets
        # here 'self' keyword is targeting the locations of each parameter

    def show(self):
        print(
            f"details of your objects are: {self.material}, {self.zips}, {self.pockets}"
        )


reebok = Factory("Lether", 3, 2)  # three positional arguments
# 'self' leyword is targeting the location of 'reebok'
campus = Factory("Plastic", 4, 5)
print(reebok.material)  # this will print the material of 'reebok'
print(campus.pockets)  # this will print the pockets amount of 'campus'

reebok.show()"""


"""class Student:
    def __init__(self, name):
        self.name = name  # instance attribute


# creating an object with value

s = Student("Talib")

# Accessing the attribute
print(s.name)"""

# Types of attributes and methods
# Types of attribute
""""class Animal:
    name = "cat"  # Class attribute: (a normal variable created inside a class is class attribute)

    # an attribute created using an instance like self.name, self.color, self.age etc. it is known as instance attribute
    def __init__(self, color):
        self.color = color   # Instance attribute"""

# Types of methods
# 1. Instance method: an instance method works with instance (object) of the class
# this method can access and modify instance attributes.

""""class MyClass:
    def instance_method(self):      # Instance method
        print("This is an instance method")"""

# 2. Class method: This method works with calss itself, it will not target the instance (object).
# We have to use "@classmethod" decorator for creating the class method
# it takes "cls" as its first parameter.


""""class MyClass:
    @classmethod  #decorator
    def class_method(cls): # 'cls': it will target the location of class "MyClass"
        print("This is class method")"""


# 3. Static method: this method doesnot access class or instance directly,
# it also uses a decorator "@staticmethod"
# it just acts like a regular function placed inside a class.

""""class MyClass:
    @staticmethod
    def static_method():
        print("this is a static method")"""

# All methods and attributes in one class


""""class MyClass:
    name = "talib"  # Class attribute

    def __init__(self, age):        # '__init__' its a dunder method
        self.age = age  # Instance attribute

    def instance_method(self):  # Instance method
        print("This is an instance method")

    @classmethod  # decorator
    def class_method(cls):  # 'cls': it will target the location of class "MyClass"
        print("This is class method")

    @staticmethod  # decorator
    def static_method():
        print("this is a static method")


obj = MyClass(18)       # calling "MyClass" class
obj.instance_method()   # calling instance method
obj.class_method()      # calling class method
obj.static_method()     # calling static method"""


# Four Pillors

# 1. Inheritence: Inheritence allows a class (child class) to inherit   properties
## and behaviours (attributes and methods) from another class (parent class).


""""class Parent:  # parent class / super class
    a = "Hello i am attribute mentioned inside Factory class"

    def hello(self):
        print("hello i am method mentioned inside factory class")

# A child class will accept parent class as parameter
class Child(Parent):  # child class / subclass 
    pass


obj = Parent()  # calling parent class
print(obj.a)  # printing 'a' attribute of class 'Parent'
obj.hello()  # accessing hello method


obj2 = Child()  # Calling Child class. it has all the access of regarding Parent class
print(obj2.a)   # printing 'a' attribute of class 'Parent' by using child class
obj2.hello()    # # accessing hello method using child method"""


# Constructor in inheritence
""""class Animal:
    def __init__(self, name):
        self.name = name

    def show(self):
        print(f"Your name is {self.name}")


class Human(
    Animal
):  # Child class will also have access to the constructor function in parent class
    pass


animal1 = Animal("Lion")  # calling parent class
animal1.show()

person1 = Human("Talib Akram")  # Calling child class
person1.show()  # accessing the method through child class"""


# we want more parameters in child functions


""""class Animal:
    def __init__(self, name):  # initialized name in Animal class
        self.name = name

    def show(self):
        print(f"Hello your name is {self.name}")


class Human(Animal):
    def __init__(self, name, age):  # we wanted age in "Human" class
        super().__init__(name)  # name is already initialized in Animal class
        self.age = age  # Initialized age in Human class

    def show(self):  # created another method for printing age separately for humans
        print(f"Hello your name is {self.name} and your age is {self.age}")


animal = Animal("Lion")
animal.show()

human = Human("Talib Akram", 19)
human.show()"""


# Multiple Inheritence


""""class Animals:
    name1 = "Lion"


class Humans:
    name2 = "Talib Akram"


class Robots(Animals, Humans):
    name3 = "Artificial Intelligent"


obj = Robots()
print(obj.name1)

print(obj.name2)

print(obj.name3)"""


""""class Animals:
    def __init__(self, name):
        pass


class Humans:
    def __init__(self, name, age):
        pass


class Robots(Humans, Animals):  # it will target first-given parameter
    name3 = "Artificial Intelligent"


obj = Robots("Talib Akram", 19)  ## it will target first-given parameter in Robots class"""


""""class Father:
    def skills(self):
        print("Coding")


class Mother:
    def skills(self):
        print("Cooking")


class Child(Mother, Father):
    def show(self):
        print("I have multiple skills")


obj = Child()
obj.skills()"""


# Multilevel Inheritence


""""class Factory:
    def __init__(self, material, zips):
        self.material = material
        self.zips = zips


class KarachiFactory(Factory):
    def __init__(self, material, zips, color):
        super().__init__(material, zips)
        self.color = color


class HyderabadFactory(KarachiFactory):
    def __init__(self, material, zips, color, pockets):
        super().__init__(material, zips, color)
        self.pockets = pockets

    def show(self):
        print(
            f"Your product details are {self.material} material, {self.zips} zips, {self.color} color and {self.pockets} pockets"
        )


obj = HyderabadFactory("Lether", 3, "Blue", 4)
obj.show()"""


# Polymorphism


# 1. Method Overriding   (works always with inheritence)
""""class Animal:
    def show(self):
        print("I am animal & my name is lion")


class Human(Animal):
    def show(self): #Method overriding due to same names of methods
        print("I am human and my name is Talib Akram")


obj = Human()
obj.show()"""


# 2. Duck Typing
""""class Animal:
    def show(self):
        print("I am Lion")


class Human:
    def show(self):
        print("I am Talib Akram")


obj1 = Animal()
obj2 = Human()

obj1.show()
obj2.show()"""


# Encapsulation
# Access Modifiers in python
# Access modifiers means how we give access of our attributes and methods to objects or inherited classes


# 1. Public Attributes and methods: till now every attribute and method we have created are public means the inherited classes and objects can access them no matter what.


# 2. Protected attributes and methods: Python protected members are created using a single underscore '_'
# but it still can be accessed from outside the class
# it uses a naming covention to tell developers


""""class Factory:
    _a = "Talib Akram"

    def _show(self):
        print("Hello i am talib akram")


obj = Factory()
print(obj._a)   # so it can be accessed """

# 3. Private Atttributes and methods: it cannot be accessed from outside the class
# only from inside the class where it is defined
# In python we use '__' double underscore before name to make it private

""""class Factory:
    __a = "Talib Akram"

    def __show(self):
        print("Hello i am Talib Akram")

obj = Factory()
print(obj.__a)  # it will not be accessed and will not be printed 

obj.__show()    # it will not be accessed because we made it private usnig "__" """

# How we can print private attributes and methods


""""class Factory:
    __a = "Talib Akram"

    def show(self):
        print(Factory.__a)  # We accessed '__a' usning this but still we cant chnage name "Talib Akram"


obj = Factory()
obj.show()  # it is accessing the __a, so now it will print the __a attribute"""


""""class Demo:
    def __init__(self):
        self.name = "Talib Akram"  # public        (can be accessed)
        self._age = 19  # Protected     (can be accessed)
        self.__salary = 50000  # Private       (can not be accessed)

    def show(self):
        print("Inside the class: ")
        print("Public: ", self.name)
        print("Protected: ", self._age)
        print("Private: ", self.__salary)


obj = Demo()
obj.show()"""

# Abstraction: abstraction does not exist in python but we can achieve it by using a library
# it is used to simplify complex systems by focusing on essentials features and hiding unnecessary details

# Abstract classes and methods:

""""from abc import ABC, abstractmethod


class abstract(ABC):
    @abstractmethod
    def perimeter(self):
        pass

    @abstractmethod
    def area(self):
        pass


class square(abstract):
    def __init__(self, side):
        self.side = side

    def perimeter(self):
        print("i have also created this")

    def area(self):
        print("i have created this")


class circle(abstract):
    def __init__(self, radius):
        self.radius = radius

    def perimeter(self):
        print("i have created this")

    def area(self):
        print("i have also created this")


ob = circle(4)"""


# Dunder Methods:  "Dunder" means "Double underscore '__'"


""""class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Your name is {self.name} and age is {self.age}"

    def __add__(self, other):
        return f"Sum of your ages are {self.age + other.age}"


obj = Animal("Lion", 10)
obj2 = Animal("Dog", 20)
print(obj + obj2)"""

# if we want to add more than two objects ages;
""""class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Your name is {self.name} and age is {self.age}"

    def __add__(
        self,
        other,
    ):
        sum = 0
        for i in other:
            sum = sum + i.age
        return f"Sum of your ages is {self.age + sum}"


obj = Animal("Lion", 10)
obj2 = Animal("Dog", 20)
obj3 = Animal("Elephant", 30)
print(obj + (obj2, obj3))"""


# Decorators


""""class Animal:
    @property
    def show(self):
        print("My name is Talib Akram")


obj = Animal()
obj.show"""  # because of using "@property" decorator now you dont need to add paranthesis()


""""def decorate(func):
    def wrapper():
        print("----COMPUTER SCIENCE----")
        func()
        print("----COMPUTER SCIENCE----")

    return wrapper


@decorate
def hello():
    print("Hello, my name is Talib Akram")


hello()"""

# we want to add two numbers


""""def decorate(func):
    def wrapper(a, b, c):
        print("Bellow is your sum.")
        func(a, b, c)
        print("Thankyou!")

    return wrapper


@decorate
def sum(a, b, c):
    print(f"The sum is {a+b+c}")


sum(10, 20, 30)"""


# Args; when we accept multiple arguments without mentioning all the parameters


""""def addition(*args):
    sum = 0
    for i in args:
        sum = sum + i
    print(f"Your sum is {sum}")


addition(1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 7, 7, 5, 5, 54, 5, 45, 45, 454, 54, 54, 54, 55)"""


# Kwargs: keyword arguments, accept keyword and argument in dictionary form

""""def information(**kwargs):
    print("Your information is bellow")
    for i in kwargs:
        print(f"{i} : {kwargs[i]}")


information(name = "Talib Akram", age = 19, education = "Intermediate")"""


""""def addition(**kwargs):
    print("Your sum is bellow")
    sum = 0
    for i in kwargs:
        sum = sum + kwargs[i]
    print(sum)


addition(a=10, b=20, c=30, d=40)"""


""""def decorate(func):
    def wrapper(*args, **kwargs):
        print("Bellow is your sum")
        func(*args, **kwargs)
        print("Thankyou")

    return wrapper


@decorate
def addition(*args, **kwargs):
    sum = 0
    for i in args:
        sum = sum + i
    for i in kwargs.values():
        sum = sum + i
    print(f"Total sum is {sum}")


addition(10, 20, 30, 40, age=20, age2=30)"""


""""def decorate(func):
    def wrapper(*args, **kwargs):
        print("Bellow is your sum")
        func(*args, **kwargs)
        print("Thankyou")

    return wrapper


@decorate
def addition(*args, **kwargs):

    print(f"Total sum is {sum(args) + sum(kwargs.values())}")


addition(10, 20, 30, 40, age=20, age2=30)"""


# list, dictionary & set comprehension (if you want to write your code in one line)

# List comprehension

""""l = [i for i in range(1, 21) if i % 2 == 0]
print(l)"""

# Dictionary comprehension

""""l = {i: i**2 for i in range(1, 20) if i % 2 == 0}
print(l)"""

# Set comprehension

""""l = {i for i in range(1, 21) if i % 2 == 0}
print(l)"""


# Lambda function

""""addition = lambda a, b: a + b

print(addition(10, 20))"""

""""num = lambda a: "even" if a % 2 == 0 else "odd"
print(num(4))"""


# Map, filter and zip

""""l = [1, 2, 3, 4, 5, 6]
result = map(lambda a: a * 3, l)

print(list(result))"""


""""l = [1, 2, 3, 4, 5, 6]


def numbers(a):
    a = a**2
    return a


result = map(numbers, l)
print(list(result))"""

""""l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = filter(lambda a: True if a % 2 == 0 else False, l)

print(list(result))"""


""""l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def even(a):
    if a % 2 == 0:
        return True
    else:
        return False


result = filter(even, l)
print(list(result))"""
