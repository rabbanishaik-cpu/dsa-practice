def is_prime(num):
    if num<2:
        return False
    for i in range(2,num):
        if num % i == 0:
            return False
    return True
N=10
for num in range(1,N+1):
    if is_prime(num):
        print(num)
