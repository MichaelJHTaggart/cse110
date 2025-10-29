import math

square = float(input("What is the length of a side of a the square? "))
rectangle_length = float(input("What is the length of rectangle? "))
rectangle_width = float(input("What is the width of the rectangle? "))
circle_radius = float(input("What is the radius of the circle? "))
square_centimeters = float(input("What is the length of a side of a the square in centimeters? "))

square_area = square ** 2
rectangle_area = rectangle_length * rectangle_width
circle_area = (circle_radius ** 2) * math.pi
square_centimeters_area = square_centimeters ** 2
square_meters_length = square_centimeters / 100
square_meters_area = (square_centimeters * 1/10000) ** 2

print(f"The area of the square is {square_area:.1f}")
print(f"The area of the rectangle is: {rectangle_area:.1f}")
print(f"The area of the circle is: {circle_area:.1f}")
print(f"The area of the square in centimeters is: {square_centimeters_area:.1f}")
print(f"The area of the square in meters is: {square_meters_area}")
