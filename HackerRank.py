#Ques 1 :-#You can just as easily store a string as a variable and then print it to stdout:

# my_string = "Hello, World!"
# print(my_string)
# my_string="Hello, World!"
# print(my_string)


# Ques2:- If-else
import math
import os
import random
import re
import sys



if __name__ == '__main__':
    n = int(input().strip())
    if n %2==0:
        if 2<=n<=5:
            print("Not Weird")
        elif 6<=n<=20:
            print("Weird")
        elif n>20:
            print("Not Weird")
    else:
        print("Weird")

# Question 3:- Arithmetic Operation
if __name__ == '__main__':
    a = int(input())
    b = int(input())
    print(a+b)
    print(a-b)
    print(a*b)

Quest4:- division operators.
if __name__ == '__main__':
    a = int(input())
    b = int(input())
    print(a//b)
    print(a/b)

Quest5:-For all non negative integer i<n,print i^2.
if __name__ == '__main__':
    n = int(input())
    for i in range(n):
        print(i**2)

Quest6:- n=5,Print the string Function 12345.
if __name__ == '__main__':
    n = int(input())
    for i in range(1,n+1):
        print(i,end="")

# Quest7:- Consider a list (list = []). You can perform the following commands:

# insert i e: Insert integer  at position .
# print: Print the list.
# remove e: Delete the first occurrence of integer .
# append e: Insert integer  at the end of the list.
# sort: Sort the list.
# pop: Pop the last element from the list.
# reverse: Reverse the list.
if __name__ == '__main__':
    N = int(input())
    lst = []

    for _ in range(N):
        command = input().split()

        if command[0] == "insert":
            lst.insert(int(command[1]), int(command[2]))

        elif command[0] == "print":
            print(lst)

        elif command[0] == "remove":
            lst.remove(int(command[1]))

        elif command[0] == "append":
            lst.append(int(command[1]))

        elif command[0] == "sort":
            lst.sort()

        elif command[0] == "pop":
            lst.pop()

        elif command[0] == "reverse":
            lst.reverse()


