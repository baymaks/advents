import numpy as np

def load_input():
    # Initialize two empty lists to store the two lists
    lists = []
    # Open the file in read mode
    with open('input.txt', 'r') as file:
        # Loop through each line in the file
        for line in file:
            # Strip any extra whitespace and split the line into two parts
            values = line.strip().split()
            
            # Convert the values to integers and append them to the respective lists
            lists.append(list(map(int,values)))

    # Print the arrays (optional)
    print("The first 5 lines of the lists are: ")
    print("List:", lists[0:5])
    print("\n")

    return lists


def load_input_as_dict():
    # Initialize two empty lists to store the two lists
    dict1 = {}
    dict2 = {}

    # Open the file in read mode
    with open('input.txt', 'r') as file:
        # Loop through each line in the file
        for line in file:
            # Strip any extra whitespace and split the line into two parts
            values = line.strip().split()
            
            # Convert the values to integers and append them to the respective dicts
            num1 = int(values[0])
            num2 = int(values[1])

            dict1[num1] = dict1.get(num1, 0) + 1
            dict2[num2] = dict2.get(num2, 0) + 1

    # Print the arrays (optional)
    print("The first 5 lines of the dicts are: ")
    print("dict 1:", dict1)
    print("dict 2:", dict2)
    print("\n")

    return dict1, dict2

## 1. The levels are either all increasing or all decreasing.
## 2. Any two adjacent levels differ by at least one and at most three.

def filter1(l: list):
    return all( x > 0 for x in l ) or all( x < 0 for x in l ) 

## assumes the list elements are positive
def filter2(l: list):
    return all( 0 < x < 4 for x in l )

def func1(list_ok: list):
    
    vals = [np.array(x[:-1]) - np.array(x[1:]) for x in list_ok]
    inc_or_dec = [l for l in vals if filter1(l)]
    diff = [l for l in inc_or_dec if filter2(np.abs(l))]

    return diff

def solution1():
    lists = load_input()
    answer = func1(lists)

    print("The answer is: ")
    print(len(answer))
    print("\n")

def test1():
    list_test = [[7, 6, 4, 2, 1],
                 [1, 2, 7, 8, 9],
                 [9, 7, 6, 2, 1],
                 [1, 3, 2, 4, 5],
                 [8, 6, 4, 4, 1],
                 [1, 3, 6, 7, 9]]

    answer = func1(list_test)
    print("The answer is: ")
    print(len(answer))
    print("\n")

## 0. If removing a single level from an unsafe report would make it safe, the report instead counts as safe.
## 1. The levels are either all increasing or all decreasing.
## 2. Any two adjacent levels differ by at least one and at most three.

def apply0(l: list):

    x = l

    for i in range(len(l)):
        x = np.delete(l, i)
        val = np.array(x[:-1]) - np.array(x[1:])
        filt1 = filter1(val)
        if filt1 and filter2(np.abs(val)):
            return True

def func2(list_ok: list):
    re_lvl = [l for l in list_ok if apply0(l)]

    return re_lvl

def solution2():
    lists = load_input()
    answer = func2(lists)

    print("The answer is: ")
    print(len(answer))
    print("\n")

def test2():
    list_test = [[7, 6, 4, 2, 1],
                 [1, 2, 7, 8, 9],
                 [9, 7, 6, 2, 1],
                 [1, 3, 2, 4, 5],
                 [8, 6, 4, 4, 1],
                 [1, 3, 6, 7, 9]]

    answer = func2(list_test)
    print("The answer is: ")
    print(len(answer))
    print("\n")
        

solution2()
test2()


