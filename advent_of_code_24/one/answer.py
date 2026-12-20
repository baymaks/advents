import numpy as np

def load_and_sort_input():
    # Initialize two empty lists to store the two lists
    list1 = []
    list2 = []

    # Open the file in read mode
    with open('input.txt', 'r') as file:
        # Loop through each line in the file
        for line in file:
            # Strip any extra whitespace and split the line into two parts
            values = line.strip().split()
            
            # Convert the values to integers and append them to the respective lists
            list1.append(int(values[0]))
            list2.append(int(values[1]))

    list1 = np.sort(np.array(list1))
    list2 = np.sort(np.array(list2))

    # Print the arrays (optional)
    print("The first 5 lines of the lists are: ")
    print("List 1:", list1[0:5])
    print("List 2:", list2[0:5])
    print("\n")

    return list1, list2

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


def solution1():
    list1, list2 = load_and_sort_input()
    answer = np.sum(np.abs(list1 - list2))
    print("The answer is: ")
    print(answer)
    print("\n")

def solution2():
    dict1, dict2 = load_input_as_dict()
    answer = 0

    for i in dict1.keys():
        answer += i * dict2.get(i, 0) * dict1[i]

    print("The answer is: ")
    print(answer)
    print("\n")

def test1():
    list1 = np.sort(np.array([3,4,2,1,3,3]))
    list2 = np.sort(np.array([4,3,5,3,9,3]))
    answer = np.sum(np.abs(list1 - list2))
    print("The answer is: ")
    print(answer)
    print("\n")

def test2():
    list1 = np.sort(np.array([3,4,2,1,3,3]))
    list2 = np.sort(np.array([4,3,5,3,9,3]))
    
    dict1 = {}
    dict2 = {}

    for i in range(len(list1)):
        dict1[list1[i]] = dict1.get(list1[i], 0) + 1
        dict2[list2[i]] = dict2.get(list2[i], 0) + 1

    score = 0 
    for i in dict1.keys():
        score += i * dict2.get(i, 0) * dict1[i]

    print(dict1)
    print(dict2)

    print("The score is: ")
    print(score)
        
solution2()


