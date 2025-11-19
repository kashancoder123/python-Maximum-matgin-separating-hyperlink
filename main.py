# Program to show a simple separating line (margin) between two groups of points

import matplotlib.pyplot as plt

# Group 1 - Red points (Class A)
x1 = [1, 2, 2, 3]
y1 = [2, 3, 1, 2]

# Group 2 - Blue points (Class B)
x2 = [6, 7, 8, 7]
y2 = [7, 6, 8, 5]

# Draw points 
plt.scatter(x1, y1, color='red', label='Class A')
plt.scatter(x2, y2, color='blue', label='Class B')

# Draw a simple separation line 
x_line = [0, 10]
y_line = [4, 4] # This line separates red and blue groups
plt.plot(x_line, y_line, 'k--', label='Separation Line')

# Add labels and title
plt.title("Simple Example of Maximum Separator")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend()
plt.show()