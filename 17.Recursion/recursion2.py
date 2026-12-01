#2
def reverse_num(n):
    if n<10:
        return n
    reverse=n%10
    return reverse_num(n//10)

print(reverse_num(345))    






#6

def prime(n, divisor=2):
    if divisor == n:
        return True

    if n % divisor == 0:
        return False

    return prime(n, divisor + 1)

print(prime(29))

