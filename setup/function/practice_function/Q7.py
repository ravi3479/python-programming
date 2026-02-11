'''def factorial(n):
    if n == 0 or n ==1:
        return 1
    return factorial (n-1)*n

print(factorial(6))'''
def sum_of_digits(n):
    if n==0:
        return 0;
    return n%10+sum_of_digits(n//10)

print(sum_of_digits(7536))