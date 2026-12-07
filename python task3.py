'''#smallest of two number

a=int(input())
b=int(input())
if a<b:
    print(a)
else:
    print(b)

#largest of two numbers

a=int(input())
b=int(input())
if a>b:
    print(a)
else:
    print(b)
    
'''
#abolute value
n=int(input())
if n<0:
    print(-n)
else:
    print(n)

#even or odd
    
n=int(input())
if n%2==0:
    print("even")
else:
    print("odd")
     
#multiple of 5
n=int(input())
if n%5==0:
    print("multiple of 5")
else:
    print("not a multiple of 5")

#multiple of 10
n=int(input())
if n%10==0:
    print("multiple of 10")
else:
    print(" not multiple of 10")

# two digit number
n=int(input())
if n>=10 and n<=99:
    print("two digit number")
else:
    print("not a digit number")

# three digit number
n=int(input())
if n>=100 and n<=999:
    print("three digit number")
else:
    print("not a digit number")
    
#ends with zero    
n=int(input())
if n%10==0:
    print("end with zero")
else:
    print("does not end with zero")

#square comperison
n=int(input())
if n>=50:
    print("square")
else:
    print("below")

#difference check
a=int(input())
b=int(input())
if a-b:
    print(a)
else:
    print(b)
#student pass or fail
marks=int(input())
if marks>=50:
    print("pass")
else:
    print("fail")
#divisible by 10
n=int(input())
if n%10==0:
     print("divisible by 10")
else:
    print("not divisible by 10")
# biggest digit of atwo digit number
n=int(input())
first=n%60
second=n//60
if first>second:
    print(first)
else:
    print(second)
# exam difficulty
choice=int(input())
if choice==1:
    print("exam will be easy")
else:
    print("exam will be defficult")
# permission to pay
value=int(input())
if value==1:
    print("you can out not play")
else:
    print("you cannot go out and play")
# square or rectangle
length=int(input())
breath=int(input())
if length==breath:
    print("square")
else:
    print("rectangle")
#uppercase ascll value
n=int(input())
if n>=65 and n<=90:
    print("uppercase alphabet")
else:
    print("not an uppercase alphabet")
#lowercase ascll value
n=int(input())
if n>=97 and n>=122:
    print("lowercase alphabet")
else:
    print("not a lowercase alphabet")
#numeric character ascll value
n=int(input())
if n>=48 and n<=57:
    print("numeric character")
else:
    print("not a numeric character")
    
    
    
    

    
    
    
    

     
     
    
    
