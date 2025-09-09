def add(a,b):
    result = a+b
    return result

print(add('hong',' gildong'))

def sum_and_mul(a,b):
    return a+b,a*b

print(sum_and_mul(2,3))

sum, mul = sum_and_mul(2,3)

print(sum)
print(mul)