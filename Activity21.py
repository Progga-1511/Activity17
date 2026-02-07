def greet(name, message='Hi'):
    return f"{message} {name}"
greeting= greet('John')
print(greeting)

def total_calc(bill_amount, tip_perc):
    total=bill_amount*(1 + 0.01*tip_perc)
    total= round(total,2)
    print(f"Please pay ${total}")
bill_amount=float(input("Bill amount: "))
tip_perc=float(input("Tip percentage: "))
total_calc(bill_amount, tip_perc)

def cube(number):
    return number*number*number

def square(number):
    return number*number

def by_three(number):
    if number %3==0:
        return cube(number)
    elif number %4==0 or number %2==0:
        return square(number)
    else:
        return False

N=int(input("Number: "))
result=by_three(N)
print(result)

def fact(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fact(n-1)

n=int(input("Number: "))
print("Factorial value: ", fact(n))