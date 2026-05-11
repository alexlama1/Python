# # # Inside the editor, complete the following steps:
# # # Create a parent class Animal with an _init_ that takes name
# # # Add a method speak that prints the name
# # # Create a child class Dog that inherits from Animal
# # # Create an object d1 = Dog("Rex")
# # # Call d1.speak()

# # class Animal:
# #     def __init__(self,name):
# #         self.name = name

# #     def speak(self):
# #         print(self.name)
# # class Dog(Animal):
# #     pass
# # d1 = Dog("Rex")
# # d1.speak()

# # Inside the editor, complete the following steps:
# # Create a class Cat with a method sound that prints "Meow"
# # Create a class Fox with a method sound that prints "Wa-pa-pa-pa-pa-pow!"
# # Create objects c1 = Cat() and f1 = Fox()
# # Call sound() on both objects

# class Cat:
#     def sound(self):
#         print("Meow")
# class Fox:
#     def sound(self):
#         print("Wa-pa-pa-pa-pa-pow!")

# c1=Cat()
# f1=Fox()
# c1.sound()
# f1.sound()

# Inside the editor, complete the following steps:
# Create a class ScoreBoard
# Add an _init_ with a score parameter and store it as a private attribute
# Add a method called get_score that returns the private score
# Create an object s1 with a score of 0
# Print the score of s1

class ScoreBoard:
    def __init__(self,score):
        self.__score = score
    def get_score(self):
        return self.__score
s1= ScoreBoard(0)
print(s1.get_score())