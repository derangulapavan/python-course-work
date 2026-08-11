Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
x= input()
hi
x
'hi'
#user input topic
x= input()
pavan
x
'pavan'
name = input()
karthik
name
'karthik'
name = input("enter your name:")
enter your name:karthik,karim
name
'karthik,karim'
age = input("eneter your age:")
eneter your age:23
age
'23'
type(age)
<class 'str'>
names = input("Enter the names:")
Enter the names:karthik karim kowshik
names
'karthik karim kowshik'
names.split()
['karthik', 'karim', 'kowshik']
names = input("Enter the names: ").split()
Enter the names: 1 2 3 4 5 6 7 
names
['1', '2', '3', '4', '5', '6', '7']
map(int,names)
<map object at 0x0000011843CCFA40>
list(map(int,names))
[1, 2, 3, 4, 5, 6, 7]
values = list(map(int,input().split()))
values
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    values = list(map(int,input().split()))
ValueError: invalid literal for int() with base 10: 'values'
12345\745620.
SyntaxError: unexpected character after line continuation character

7 1 2 3
SyntaxError: invalid syntax
values = list(map(float,input().split()))
1 2 3 4 
values
[1.0, 2.0, 3.0, 4.0]
values = list(map(int,input().split())
1 2 3 4 5 6
              
SyntaxError: '(' was never closed
names = set(input().split())
              
pavan tyu tyu
names
              
{'tyu', 'pavan'}
values= set(map(int,input().split()))
              
pavan tyu karthik santosh
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    values= set(map(int,input().split()))
ValueError: invalid literal for int() with base 10: 'pavan'
ValueError: invalid literal for int() with base 10: 'pavan'
              
SyntaxError: invalid syntax

a,b=[1,2]
              
a
              
1

b
              
2
a,b=(1,2)
              
a
              
1

b
              
2
email,password = input("Enter the email and password: ").split()
              
Enter the email and password: derangulapavan58@gmail.com and Pavan97
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    email,password = input("Enter the email and password: ").split()
ValueError: too many values to unpack (expected 2, got 3)
email,password = input("Enter the email and password: ").split()
              
Enter the email and password: derangulapavan58@gmail.com 54321
email
              
'derangulapavan58@gmail.com'
password
              
'54321'
a,b,c = list(map(int,input().split()))
              
123
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    a,b,c = list(map(int,input().split()))
ValueError: not enough values to unpack (expected 3, got 1)
a,b,c = list(map(int,input().split()))
              
1 2 3
a
              
1
b
              
2
c
              
3
name,marks=input().split
              

Traceback (most recent call last):
  File "<pyshell#50>", line 1, in <module>
    name,marks=input().split
TypeError: cannot unpack non-iterable builtin_function_or_method object
name,marks=input().split()
              

Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    name,marks=input().split()
ValueError: not enough values to unpack (expected 2, got 0)
name,marks=input().split
              
sajid 86
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    name,marks=input().split
TypeError: cannot unpack non-iterable builtin_function_or_method object
name
              
'karthik,karim'
marks
              
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    marks
NameError: name 'marks' is not defined. Did you mean: 'vars'?

e=eval(input())
              
1
e
              
1
e= eval(input())
              
12.34
e
              
12.34
e = eval(input())
              
12345.7
e
              
12345.7
e = eval(input())
              
pavan
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    e = eval(input())
  File "<string>", line 1, in <module>
    __import__('idlelib.run').run.main(True)
NameError: name 'pavan' is not defined
e=eval(input())
              
"pavan"
e
              
'pavan'
e = eval(input())
              
[1,2,3,4,5,6,7]
e
              
[1, 2, 3, 4, 5, 6, 7]
e = eval(input())
              
{1,2,3,,4,5,}
Traceback (most recent call last):
  File "<pyshell#67>", line 1, in <module>
    e = eval(input())
  File "<string>", line 1
    {1,2,3,,4,5,}
           ^
SyntaxError: invalid syntax
e = eval(input())
              
{1:1,2:2,3:3}
e
              
{1: 1, 2: 2, 3: 3}
e=eval(input())
              
2+3*4+5*8
e
              
54
s=' '
              
s
              
' '
s='codegnan'
              
s
              
'codegnan'
'codegnan+pfs
              
SyntaxError: unterminated string literal (detected at line 1)
"codegnan"+"pfs"
              
'codegnanpfs'
"codegnan*9
              
SyntaxError: unterminated string literal (detected at line 1)
'codegnan'*7
              
'codegnancodegnancodegnancodegnancodegnancodegnancodegnan'
codegnan*12
              
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    codegnan*12
NameError: name 'codegnan' is not defined
"codegnan"*10
              
'codegnancodegnancodegnancodegnancodegnancodegnancodegnancodegnancodegnancodegnan'
s="codegnan"
              
s[4]
              
'g'
s[-4]
              
'g'
s[-3]
              
'n'
a= "pavan"
              
a
              
'pavan'
"pavan"+"hi"
              
'pavanhi'
s='codegnan'
              
s[4]
              
'g'
>>> s[-1]
...               
'n'
>>> s[1]
...               
'o'
>>> s[-2]
...               
'a'
>>> names = 'pavan abdul srinivas dheeraj'
...               
>>> names[0]
...               
'p'
>>> #s[start:end+1:step]=>s[o:len:1]
...               
>>> names[0:5]
...               
'pavan'
>>> names[:5]
...               
'pavan'
>>> names
...               
'pavan abdul srinivas dheeraj'
>>> names[::-1]
...               
'jareehd savinirs ludba navap'
>>> names[::2]
...               
'pvnadlsiia hea'
>>> names
...               
'pavan abdul srinivas dheeraj'
>>> 'pavan' in names
...               
True
>>> 'srinivas' in names
...               
True
>>> 'sajid' in names
...               
False
>>> 'pavan' not in names
...               
False
