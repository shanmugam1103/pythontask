'''
#linear search
fst = [101,205,304,405,502]
target = 304
for i in range(len(fst)):
    if fst[i]==target:
        print("eliments fount at index",i)
        break
#find second largest

fst=[45,12,89,67,34,90]
first=second=0
for n in fst:
    if n>first:
        second=first
        first=n
    elif n>second:
        second=n
print(second)

#find second smallest
fst=[45,12,89,67,34,90]
first=second=9999
for n in fst:
    if n<first:
        second=first
        first=n
    elif n<second:
        second=n
print(second)

#sort without built in function
fst=[64,34,25,12,22,11,90]
for i in range(len(fst)):
    if j in range(len(fst)-1):
        if fst[j],fst[j+1]>fst[j+1]:
            1st[j],1st[j+1]==1st[j+1],1st[j]
(fst)

#remove duplicate
fst=[10,20,10,30,20,40]
result=[]
for n in list:
    if n not in result:
        result.append(n)
print(result)

#find missing number

fst = [1,2,3,5,6]
n = 6
target=n*(n+1)//2
print(target-sum(fst))

#find common elements
a=[10,20,30,40]
b=[30,40,50,60]
result=[]
for n in a:
    if n in b:
        result.append(n)
print(result)

#move zeros
fst=[0,5,0,3,8,0,2]
result=0
zero=0
for n in list:
    if n%2==0:
        zero.append(n)
     else:
        result.append(n)
print(result,zero)

#frequency of elements
fst=[10,20,10,30,20,10]
freq=[]
for n in freq:
    if freq(n)+=1
    else:
        freq(n)=1
for k in freq:
    print(k,":",freq(k))

#stock prices analyist
prices=[120.5,132.0,118.4,145.2,128.9]
highest=max(prices)
lowest=min(prices)
average=sum(prices)/len(prices)
print("highest:",highest)
print("lowest:",lowest)
print("average:",average)

#duple search
t=[101,202,303,404]
target=303
for i in range(len(t)):
    if t[i]==target:
        print("index",i)
        break
        
#tuple sorting
t=[50,10,40,20,30]
result=tuple(sorted(t))
print(result)
print(t)

#find maximum and minimum
t=[15,82,24,95,33]
maximum=t[0]
minimum=t[0]
for n in t:
    if n>maximum=n:
        maximum=n
    else:n<minimum=n
        minimum=n
print("max:",maximum,"min:",minimum)

#count duplicate values
t=[10,20,10,30,20,10]
freq:{}
for n in freq:
    if freq(n)+=1
    else:
       freq(n)=1
for k in freq:
    print(k,":",freq(k))
    
#remove duplicate value
t=(1,2,3,4,4,5)
result=[]
for n in t:
    if n not in result:
        result.append(n)
print(result)

#tuple comparison
T1=(1,2,3)
T2=(3,2,1)
result=sorted(T1)=sorted(T2)
print("equal elements:",result)

#find common element
a=(10,20,30,40)
b=(30,40,50,60)
result=[]
for n in a:
    if n in b:
        result.append(n)
print(result)        

#student ranging
marks=(78,92,88,95,60)
s,sorted(marks,reverse=true)
print("top3:",s(0),s(1),s(2))
'''
#tuple of employee records
employee=(("E101","Arun",45000),("E102","priya",52000),("E103","Kumar",48000))
highest=employee(0)
for emp in employee:
          if emp(2)>highest(2):
          highest=employee
print("highest salary:",highest)
'''
#sort employee records
employee=(("E101","Arun",45000),("E102","priya",52000),("E103","Kumar",48000))
result=tuple(sorted(employee,key=lambda x:x[2]))
print(result)
'''

          
    


        

    
        

        





        


            
            

            
