# Function A
#def get_first(data):
   #return data[0]

#  O(1)
# The function always performs a single index lookup , so its running time remains constant no matter the scale.
    
 # Function B
#def count_matches(data, target):
   # count = 0
   # for item in data:
        #if item == target:
           # count += 1
    #return count  
# O(n)
# The function examines each element in the list exactly once, so its running time increases linearly with the size of the input.

# Function C
#def all_pairs(data):
   # pairs = []
   # for i in range(len(data)):
      #  for j in range(len(data)):
            #pairs.append((data[i], data[j]))
    #return pairs

# O(n²) python code to square n**2  to get ² = Alt + 0178 
# The function uses two nested loops that each iterate n elements, resulting in n × n total iterations.


# Function D
#def mystery(n):
    #count = 0
   # while n > 1:
       # n = n // 2
       # count += 1
   # return count

# O(log n)
# The function divides the value of n by 2 on each iteration, so the number of iterations grows logarithmically with size.

# Function E
#def process(data):
    ## sorted_data = sorted(data)  # Line 2
   # first = data[0]             # Line 3
   # return total, sorted_data, first

# O(n log n)

# use of sorted data makes it slow at this point which dominates the overall run time.


import time 
import random


def count_pairs_nested(numbers, target):
    """Counting pairs nested initialize > update > return  O(n²) """
    count = 0 # initialize the counter; starts at 0 because no matching pairs exist
    
    for i in range(len(numbers)): 
    # sets up parameters for first number in the pair    

        for j in range(i + 1, len(numbers)):                         
        # sets up parameters for second number in the pair
        # i holds the place of number in the list, j starts + 1 ahead of i
            if numbers[i] + numbers[j] == target: 
                # checks if pairs add up to target
                count += 1 # count = count + 1  updates count by +1
    return count  # returns total count


def count_pairs_set(numbers, target):
    """Counting pairs with set initialize > update > return. overall O(n)"""
    count = 0   # initialize the counter starts @ 0 no matching pairs
    seen = set() #initialize empty set to hold numbers
    
    
    for number in numbers:
        needed = target - number #find missing pair value: number + needed = target
        if needed in seen:
           
            count += 1 # update count 
       
        seen.add(number) #  update the set by storing the current number
   
    return count

def benchmark(func, numbers, target):
    """Time Study"""
    start = time.perf_counter() # starting the timer
    # perf_counter() provides a high-resolution timer for benchmarking.
    func(numbers, target)
    end = time.perf_counter() # ends timer
    return end - start  # calculates the elapsed time diffrence
target = 1000
sizes = [1000, 5000, 10000]

print(f"{'Size':<10}{'Nested O(n²)':<20}{'Set O(n)':<20}")
print("-" * 50)

for size in sizes:
    data = list(range(size))
    random.shuffle(data)

    t1 = benchmark(count_pairs_nested, data, target)
    t2 = benchmark(count_pairs_set, data, target)

    print(f"{size:<10}{t1:<20.6f}{t2:<20.6f}")
 
# ai suggestion  perf_counter() for short duration fractional seconds over 
 # using time() verified in py docs 3.14.6 even more accurate upgrade to benchmark testing.
    #time.perf_counter_ns() return time in nanoseconds.
