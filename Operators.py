Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#DAY-3 OPERATORS

#1.Arithmatic Operators->+,-,*,//,/,**,%
#2.Assignment Operators->+=,-=,*=,//=,/=,**=,%=
#3.Comparision Operators-> <,>,<=,>=,!=,==
#4.Logical Opearots-> and,or,not
#5.Identify Operators->is,is not
#6.Membership Operators->in,not in
#7.Bitwise Operators-> &,|,~,^,<<,>>

#//->int division
#/->float division


#Arithmatic operators:
a=7
b=6
print(a+b)
13
print(a-b)
1
print(a*b)
42
print(a//b)
1
print(a/b)
1.1666666666666667
print(a%b)
1
print(a**b)
117649

#Assignment Operators:
a=2
b=5
a+=
SyntaxError: invalid syntax
a+=b

a+=b
a+=b

#Assignment Operatos:
c=3
d=4
c+=d
c
7

c-=d
c
3

c*=d
c
12

c//=d
c
3

c/=d
c
0.75

c**=d
c
0.31640625

c%=d
c
0.31640625


d+=c
d
4.31640625

d-=c
d
4.0

d*=c
d
1.265625

d//=c
d
4.0

d/=c
d
12.641975308641975

d**=c
d
2.2316245614720884

d%=c
d
0.01678081147208843

#Comparison Operators:
a=5
b=10
a<b
True
a>b
False
b>a
True
b<a
False
a>=b
False
a<=b
True
b>=a
True
b<=a
False
a!=b
True
b!=a
True
a=4
b=4
a==b
True
b==a
True


#4.Logical Operatos:
m=8
n=12
m<n and n>m
True

m<=n and n>=m
True

m!=n and n==m
False


m<n or n>m
True
m<n or m>n
True
m>=n or n<=m
False
m!=n or n==m
True

not True
False
not False
True


#5.Identify operators:
f=10
if type(a)is int:
    print("True")

    
True

if type(a) is not int:
    print("False")

    



else:
    
SyntaxError: invalid syntax
if type(f)is int:
    print("True")

    
True
 if type(f) is not int:
     
SyntaxError: unexpected indent
if type(f)is not int:
    print("False")

    
#Membership operators:
    
#Membership operators:
    
a=1,2,3,4,5,6,7,8,9,10
if 10 in a:
    print("True")

    
True

if 10 not in a:
    print("False")

    

if 20 not in a:
    print("Not there")

    
Not there
Not there
SyntaxError: invalid syntax

#Bitwise Operators:
#Bitwise Operators:

a=4
b=6
bin(4)
'0b100'
bin(6)
'0b110'
a&b
4

a=7
b=9
bin(7)
'0b111'
bin(9)
'0b1001'
'0b1001'
'0b1001'

a&b
1

#|-pipe
a=3
b=4
bin(3)
'0b11'
bin(4)
'0b100'
a|b
7

#~(negotiation)
#FORMULA--(x+1)
a=4
-(x+1)
Traceback (most recent call last):
  File "<pyshell#180>", line 1, in <module>
    -(x+1)
NameError: name 'x' is not defined
a~
SyntaxError: invalid syntax
>>> ~(a+1)
-6
>>> 
>>> #XOR:
>>> #2 SAME->0
>>> #2 DIFF->1
>>> 
>>> a=5
>>> b=9
>>> bin(5)
'0b101'
>>> bin(9)
'0b1001'
>>> a^b
12
>>> 
>>> a=10
>>> b=2
>>> bin(a)
'0b1010'
>>> bin(b)
'0b10'
>>> a^b
8
>>> 
>>> #Left shift(<<)
>>> a=4
>>> a<<3
32
>>> 
>>> a>>2
1
>>> 
>>> #Right shift(>>)
>>> a=6
>>> a>>2
1
>>> a>>4
0
