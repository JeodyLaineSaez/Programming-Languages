import ast

loop = """
for i in range(5):
    print(i)
"""
loop_tree = ast.parse(loop)
print(ast.dump(loop_tree, indent=3))

generation = """
def count_to_three():
    yield 1
    yield 2
    yield 3

counter = count_to_three()
print(next(counter))
print(next(counter))
print(next(counter))
"""
generation_tree = ast.parse(generation)
print(ast.dump(generation_tree, indent=3))

conditions = """
x = 10
y = 5

if x > 5 and y < 10:
    print("Both conditions are true")
elif x == y:
    print("x and y are equal")
else:
    print("Neither condition is true")
"""
conditions_tree = ast.parse(conditions)
print(ast.dump(conditions_tree, indent=3))

arithmetic = """
x = 7
y = 9

calculate = (x + y) * (x - y) / 2
print(calculate)
"""

arithmetic_tree = ast.parse(arithmetic)
print(ast.dump(arithmetic_tree, indent=3))

"""
class1 = """
class Dog:
    species = "Canine"

    def __init__(self, name, age):
        self.name = name  # Instance attribute
        self.age = age    # Instance attribute

    def bark(self):
        return f"{self.name} says Woof!"
"""
class_tree = ast.parse(class1)
print(ast.dump(class_tree, indent=3))
"""