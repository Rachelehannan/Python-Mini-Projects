# -*- coding: utf-8 -*-
"""
Created on Wed Mar  4 14:11:36 2026

@author: rache
"""

n = 20
number_range = set(range(2, n+1))
primes_list = []

prime = number_range.pop()
primes_list.append(prime)
multiples = set(range(prime*2, n+1, prime))
number_range.difference_update(multiples)

#version 2

# upper bound
n = 20

#number range to be checked
number_range = set(range(2, n+1))

# empty list to append discovered primes too
primes_list = []

# while loop
while number_range:
    prime = number_range.pop()
    primes_list.append(prime)
    multiples = set(range(prime*2, n+1, prime))
    number_range.difference_update(multiples)
    
# print our list of primes
print(primes_list)

# number of primes that were found
prime_count = len(primes_list)

# largest prime
largest_prime = max(primes_list)

#summary
print(f"There are {prime_count} prime numbers between 2 and {n}, the largest of which is {largest_prime}.")

# upper bound
n = 100

#number range to be checked
number_range = set(range(2, n+1))

# empty list to append discovered primes too
primes_list = []

# while loop
while number_range:
    prime = number_range.pop()
    primes_list.append(prime)
    multiples = set(range(prime*2, n+1, prime))
    number_range.difference_update(multiples)
    
# print our list of primes
print(primes_list)

# number of primes that were found
prime_count = len(primes_list)

# largest prime
largest_prime = max(primes_list)

#summary
print(f"There are {prime_count} prime numbers between 2 and {n}, the largest of which is {largest_prime}.")

# upper bound
n = 1000

#number range to be checked
number_range = set(range(2, n+1))

# empty list to append discovered primes too
primes_list = []

# while loop
while number_range:
    prime = number_range.pop()
    primes_list.append(prime)
    multiples = set(range(prime*2, n+1, prime))
    number_range.difference_update(multiples)
    
# print our list of primes
print(primes_list)

# number of primes that were found
prime_count = len(primes_list)

# largest prime
largest_prime = max(primes_list)

#summary
print(f"There are {prime_count} prime numbers between 2 and {n}, the largest of which is {largest_prime}.")



#version 3 turning the above code into a function

def primes_finder(n):

    #number range to be checked
    number_range = set(range(2, n+1))

    # empty list to append discovered primes too
    primes_list = []

    # while loop
    while number_range:
        prime = number_range.pop()
        primes_list.append(prime)
        multiples = set(range(prime*2, n+1, prime))
        number_range.difference_update(multiples)
        
    # print our list of primes
    print(primes_list)

    # number of primes that were found
    prime_count = len(primes_list)

    # largest prime
    largest_prime = max(primes_list)

    #summary
    print(f"There are {prime_count} prime numbers between 2 and {n}, the largest of which is {largest_prime}.")

primes_finder(100)
print(primes_list) # this returns an error stating 'primes_list' is not defined, this is due to primes_list existing within the function and not outside it
                    # this can be rectified by placing a further statement at the bottom of the function as described below
                    
# version 4

def primes_finder(n):

    #number range to be checked
    number_range = set(range(2, n+1))

    # empty list to append discovered primes too
    primes_list = []

    # while loop
    while number_range:
        prime = number_range.pop()
        primes_list.append(prime)
        multiples = set(range(prime*2, n+1, prime))
        number_range.difference_update(multiples)
        
    # print our list of primes
    #print(primes_list)

    # number of primes that were found
    prime_count = len(primes_list)

    # largest prime
    largest_prime = max(primes_list)

    #summary
    print(f"There are {prime_count} prime numbers between 2 and {n}, the largest of which is {largest_prime}.")
    
    return primes_list

primes_finder(100) # prints out a vertical list of numbers, but doing the following will give the correct result

primes_list = primes_finder(100)

primes_list = primes_finder(10000000)



