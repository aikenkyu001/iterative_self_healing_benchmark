Here is your solution to remove all elements at even indices from each sublist:

def filter_even(lst):
    result = []
    for i in range(len(lst)):
        if (i % 2 == 0):
            result.append(lst[i])
    
    return result