# def fibonacci(n):
#     # Start with first two fibonacci numbers: 0 and 1
#     a, b = 0, 1
    
#     # Loop n times to print n numbers
#     for _ in range(n):
#         # Print current number (a) without line break
#         print(a, end=" ")
#         # Update: b becomes new a, and new b is sum of old a and b
#         a, b = b, a + b

# # Print first 10 fibonacci numbers
# n = 10
# fibonacci(n)


def fib(n):
    a,b=0,1
    for _ in range(n):
        print(a, end=" ")
        a,b=b,a+b
fib(10)
