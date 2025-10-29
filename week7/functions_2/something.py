# Activity Instructions
# Write functions to compute and return the areas of squares, rectangles, and circles. 
# These functions should not display the values directly, 
# but rather should return them, 
# so they could be used in other parts of the program.

# Write a function compute_area_square that accepts a single value as a parameter, and then computes the area and returns it.
# def compute_area_square(value):
#     return value*2

# side_of_square = input("What is the measurement of the side of a square? ")
# print(f"{compute_area_square(float(side_of_square))}")

# def compute_area_rectangle(value):


# Repeat the previous step to write and test the functions compute_area_rectangle and compute_area_circle.

# Write a loop to ask the user what kind of shape they have, then prompt for the length of a side, or sides, or radius, and then calls the appropriate function, and displays the result. The program should continue looping until the user enters "quit" for the shape.

# Recognize that you can compute the area of a square by passing the task along to a function that computes the areas of rectangles, by giving it the side of the square twice.

# Change your program so that the compute_area_square function doesn't compute the area directly, but instead calls the compute_area_rectangle to do the work. It should pass the square side length to it (twice) and then return the value that the compute_area_rectangle function computes.

def display_numbers(x, y):

    x = 10

x = 3

y = 4

print(display_numbers(x, y))