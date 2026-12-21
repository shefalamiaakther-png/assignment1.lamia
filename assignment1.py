# importing math for calculation

import math    

# creaing a function

def idw(grid):

# storing column position

    x_list = []
# storing row position
    y_list = []
# storing numbers
    values = []

# Collecting all known values and position

    for y, row in enumerate(grid):
        for x, number in enumerate(row):   

            if number is not None:

# save column position
                x_list.append(x)
# save row position
                y_list.append(y)
# save known number
                values.append(number)

# Calculate missing values
# storing final grid to empty list

    result = []
# working on each row
    for y, row in enumerate(grid):
# creating an empty row
        new_row = []
# working on each cell
        for x, number in enumerate(row):
# if the pixel is none
            if number is None:

                summation = 0
                weight_sum = 0
# visit each known value
                for idx, value in enumerate(values):
# find out difference between x values
                    dx = x - x_list[idx]
# find out ddifference between y values
                    dy = y - y_list[idx]
# calculating distance between
                    d = math.sqrt(dx**2 + dy**2)
# calculating weight
                    w = 1 / d**2

                    summation = summation + value * w
                    weight_sum = weight_sum + w
# avoiding dividing by zero otherwise error will occur
                if weight_sum != 0:
# only then we can calculate
                    number = summation / weight_sum
# adding known or calculated value to row
            new_row.append(number)
# adding completed row to the final grid
        result.append(new_row)

    return result


# Example input

grid = [
    [1.0, None, 3.0],
    [None, None, 2.0],
    [4.0, 5.0, None]
]

answer = idw(grid)

for row in answer:
    print(row)