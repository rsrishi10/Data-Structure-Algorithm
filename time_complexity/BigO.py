"""
BigO notation is used to measure how running time or space requirements for 
the program grows as input size grows.


time  = a * n + b 
time = a*n
time = O(n)

"""


def get_sq_number(numbers):
    squared_no = []
    for n in numbers:
        squared_no.append(n*n)
    return squared_no

print(get_sq_number([1, 2, 3, 4, 5])) # O(n)



def find_first_pe(prices, eps, index):
    pe = prices[index] / eps[index]
    return pe

print(find_first_pe([100, 100, 100], [1, 1, 1], 0)) # O(1)


def find_duplicate(numbers):
    
    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):
            if numbers[i] == numbers[j]:
                print(numbers[i] + " is duplicate")
                break  # time  = a * n^2 + b -> O(n^2)

print(find_duplicate([3,6,2,4,5,6,8,9]))

def two_for_loops(numbers):
    duplicate = None
    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):
            if numbers[i] == numbers[j]:
                duplicate = numbers[i] # -> n^2 iterations
                break
    for i in range(len(numbers)):
        if numbers[i] == duplicate: # -> n iterations
            print(numbers[i] + " is duplicate")
            break
    return duplicate
print(two_for_loops([3,6,2,4,5,6,8,9])) # time = a*n^2 + b*n + c -> O(n^2)

"""
 Suppose there is a scenario to find certain number in a list. If we go with normal loop, it will take O(n) time.
 But if we decide to use binary search, it will take O(log n) time.
 
 iteration k  = n/2^k
 1 = n/2^k
 n = 2^k
 log2(n) = log2(2^k)
 log2(n) = k * log2(2)
 log2(n) = k
 k = log2(n)
 K = log(n)
 binary search takes log(n) time.
    
"""


