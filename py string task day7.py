''''
#count characters
s="hello world"
print(len(s))

#reverse a string
s="python"
rev=""
for ch in s:
    rev=ch+rev
print(rev)

#palindrome
s="medam"
if s==s[::-1]:
    print("palindrome")
else:
    print("not palindrome")
    
#count vowels
s="interview"
count=0
for ch in s:
    if ch in  "aeiou":
       count+=1
print(count)

#count consonats
s="coding"
count=0
for ch in s:
    if ch.isalpha()and ch not in  "aeiou":
        count+=1
print(count)

#count digits
s="py1234th"
count=0
for ch in s:
    if ch.isdigit():
        count+=1
print(count)

#count spaces
s="python is fun"
count=0
for ch in s:
    if ch ==" ":
        count+=1
print(count)

#character accrrence
s="banana"
ch="a"
print(s.count(ch))

#remove spaces
s="p y t h o n"
result=s.replace(" "," ")
print(result)

#swapcase
s="pyThOn"
print(s.swapcase())

#count words
s="Data Stucture and Algorithm"
words=s.split()
print(len(words))

#longest word
s="Machine learning is powerful"
words=s.split()
longest=""
for word in words:
    if len(word)>len(longest):
        longest=word
print(longest)

#remove duplicate characters
s="programming"
result = " "
for ch in s:
    if ch not in result:
        result+=ch
print(result)

#character frequency
s="code"
for ch in s:
    print(ch,":",s.count(ch))
 
#first qepeated character
s="programing"
for ch in s:
    if s.count(ch)>1:
        print(ch)
        break

#first non repeating character
s="swiss"
for ch in s:
    if s.count(ch)==1:
        print(ch)
        break

#anagram check
s1="listen"
s2="silent"
if sorted(s1)==sorted(s2):
    print("Anagram")
else:
    print("not Anagram")
    
#reverse words
s="python is easy"
words=s.split()
words.reverse()
print(" ".join(words))

#reverse each word
s="python is easy"
words=s.split()
result=[]
for word in words:
    result.append(word[::-1])
print(result)

#remove vowels
s="education"
result=""
for ch in s:
    if ch not in "aeiou":
       result+=ch
print(result)

#string rotation
s1="ABCD"
s2="CDAB"
if len(s1)==len(s2) and s2 in s1+s2:
    print("Rotation")
else:
    print(" Not Rotation")

#most frequent character
s="success"
max_count=0
result=""
for ch in s:
    if s.count(ch)>max_count:
        max_count==s.count(ch)
        result+=ch
print(result)        

#string compression
s="aaabbc"
result=""
count=1
for i in range(len(s)):
    if i+1<len(s) and s[i]==s[i+1]:
        count+=1
    else:
         result+=s[i]+str(count)
         count=1
print(result)

#password validation
s="pass1234"
if (len(s)>=8and
    any(ch.isupper()for ch in s)and
    any(ch.islower()for ch in s)and
    any(ch.isdigits()for ch in s)):
    print("validation")
else:
    print("not validation")
    '''
#real time email valitation
email="user@gmail.com"
if("@" in email and
   "." in email and
   email.index("@")>0 and
   email.index("@")<email.rindex(".") and
   email.index("@")==email.rindex("@") and
   " " not in email):
   print("valid email")
else:
    print("valid email")
        

            
    


    
    
    



      



    



