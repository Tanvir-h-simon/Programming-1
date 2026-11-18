import math

# def say_hello(course_name):
#     return "Hello " + course_name
#
# course_name = say_hello("Hossain")

say_hello = lambda name: "Hello " + name
print(say_hello("Hossain"))

# def distance(x1, y1, x2, y2):
#     return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

distance =  lambda x1, y1, x2, y2: math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(distance(1, 1, 2 ,3))