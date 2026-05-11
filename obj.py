# # # class Human():
# # #     def __init__(self,x,y,z,a):
# # #         self.height=x
# # #         self.weight=y
# # #         self.age=z
# # #         self.name= a
    
# # #     def walk(self):
# # #         print(f"{self.name} is Walking")

# # # ansu=Human(5.5,75,23,"ansu")#cx32d lagera variable ansu 
# # # aayush=Human(5.5,85,22,"aayush")#cx42e
# # # print(ansu.age)
# # # print(aayush.height)
# # # aayush.walk()

# # # Inside the editor, complete the following steps:
# # # Create a class called Person
# # # Add an _init_ method that takes name and age as parameters
# # # Add a method called greet that prints "Hello, my name is " followed by the name
# # # Create an object p1 of the class with name "John" and age 36
# # # Call the greet method on p1

# # # class Person():
# # #     def __init__(self,name,age):
# # #         self.name = name
# # #         self.age = age
    
# # #     def greet(self):
# # #         print("Hello my name is",self.name)
    
# # # p1 = Person("John",36)
# # # p1.greet()

# # Inside the editor, complete the following steps:
# # Create a class Student with an _init_ that takes name and grade, and stores them as properties
# # Create an object s1 with name "Anna" and grade "A"
# # Print the grade of s1
# # Change the grade of s1 to "B"
# # Print the updated grade

# # class Students():
# #     def __init__(self, name ,grade):
# #         self.name = name
# #         self.grade = grade
# # s1 = Students("Anna","A")
# # print(s1.grade)
# # s1.grade ="B"
# # print(s1.grade)

# Inside the editor, complete the following steps:
# Create a class called Rectangle
# Add an _init_ method with width and height, and store them as properties
# Add a method called area that returns the width multiplied by the height
# Create an object r1 with width 5 and height 3
# Print the area of r1

class Rectangle:
    def __init__(self, width,height):
        self.width= width
        self.height= height
    def area(self):
        return self.width * self.height
r1 =Rectangle(5,3)
print(r1.area())