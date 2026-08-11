Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list of strings
subjects = input("enter your subjects:").split()
enter your subjects:telugu hindi english maths science social
subjects
['telugu', 'hindi', 'english', 'maths', 'science', 'social']
students = input("enter your student names:")
enter your student names:
students = input("enter your student names:").split()
students = input("enter your student names:").split()
enter your student names:
pavan  karthik sai sriram sandeep
SyntaxError: invalid syntax
#example2
students = input("enter your students:")
enter your students:pavan karthik sandeep sai
students
'pavan karthik sandeep sai'
students = input("enter your students:").split()
enter your students:pavan karthik sandeep sai vineeth
students
['pavan', 'karthik', 'sandeep', 'sai', 'vineeth']
#5.tuple of strings
names=tuple(input("enter your names:")).split()
enter your names:pavan karthik vineeth charan
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    names=tuple(input("enter your names:")).split()
AttributeError: 'tuple' object has no attribute 'split'
names=tuple(input("enter your names:")).split()
enter your names:pavan karthik vineeth charan
SyntaxError: multiple statements found while compiling a single statement
names = tuple(input("enter your names:")).split()
enter your names:pavan pavan
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    names = tuple(input("enter your names:")).split()
AttributeError: 'tuple' object has no attribute 'split'
names = tuple(input("enter your names:"))
enter your names:pavan karthik
names
('p', 'a', 'v', 'a', 'n', ' ', 'k', 'a', 'r', 't', 'h', 'i', 'k')
names = tuple(input("enter your names:").split())
enter your names:pavan karthik simiham amma
names
('pavan', 'karthik', 'simiham', 'amma')
#example 2
subjects = tuple(input("enter your subjects:").split())
enter your subjects:telugu hindi english science
subjects
('telugu', 'hindi', 'english', 'science')
#set of strings
#set of strings
movies = set(input("enter your movies:").split())
enter your movies:akanda sitaram annamaya
movies
{'annamaya', 'akanda', 'sitaram'}
#example2
fruits=set(input("enter your fruits:").split())
enter your fruits:mango banana apple pappaya
fruits
{'pappaya', 'mango', 'apple', 'banana'}
#list of integers
numbers=list(map(int,input("enter your numbers in order:").split()))
enter your numbers in order:654321
numbers
[654321]
#example 2
marks=list(map(int,input("enter your marks").split()))
enter your marks 50,60,70
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    marks=list(map(int,input("enter your marks").split()))
ValueError: invalid literal for int() with base 10: '50,60,70'
marks = list(map(int,input("eneter your marks:").split()))
eneter your marks:50 60 70 80
marks
[50, 60, 70, 80]
#tuple of integers
staff = tuple(map(int,input("enter your staff id's: ").split()))
enter your staff id's: y23 y56 y78 y89
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    staff = tuple(map(int,input("enter your staff id's: ").split()))
ValueError: invalid literal for int() with base 10: 'y23'
staff = tuple(map(int,input("enter your staff id's: ").split()))
enter your staff id's: 012 809 450 709
print(staff)
(12, 809, 450, 709)
#example 2
staff = tuple(map(float,input("enter your staff roll no's: ").split()))
enter your staff roll no's: 60 70 80 90 
staff
(60.0, 70.0, 80.0, 90.0)
#set of integers
values = set(map(int,input("enter your  values:").split()))
enter your  values:89 79 50 60 70
values
{70, 79, 50, 89, 60}
#set of floats
values = set(map(float,input("enter your values:").split()))
enter your values:70.2,90.6,89.6,75.2
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    values = set(map(float,input("enter your values:").split()))
ValueError: could not convert string to float: '70.2,90.6,89.6,75.2'
values = set(map(float,input("enter your values:").split()))
enter your values:70.2 50.6 78.6 79.7 89.5
values
{70.2, 78.6, 79.7, 50.6, 89.5}
#input using eval()
'''eval() can take list.,tuple,.set,.dict,.int,.float,.string.boolean'''
'eval() can take list.,tuple,.set,.dict,.int,.float,.string.boolean'
data = eval(input("enter dictionary: "))
enter dictionary: apple:fruit banana:fruit name:pavan
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    data = eval(input("enter dictionary: "))
  File "<string>", line 1
    apple:fruit banana:fruit name:pavan
         ^
SyntaxError: invalid syntax
data = eval(input("enter dictionary: "))
enter dictionary: 1:2 3:4 5:6
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    data = eval(input("enter dictionary: "))
  File "<string>", line 1
    1:2 3:4 5:6
     ^
SyntaxError: invalid syntax
>>> data = eval(input("enter dictionary: "))
enter dictionary: 5 6 7 8 9
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    data = eval(input("enter dictionary: "))
  File "<string>", line 1
    5 6 7 8 9
      ^
SyntaxError: invalid syntax
>>> data = eval(input("enter dictionary: "))
enter dictionary: {1:3,3:5,4:5}
>>> data
{1: 3, 3: 5, 4: 5}
>>> type(data)
<class 'dict'>
>>> #list input eval()
>>> value = eval(input("enter list:"))
enter list:["pavan","age":23]
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    value = eval(input("enter list:"))
  File "<string>", line 1
    ["pavan","age":23]
                  ^
SyntaxError: invalid syntax
>>> value = eval(input("enter list:"))
enter list:[1 2 3 4 5]
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    value = eval(input("enter list:"))
  File "<string>", line 1
    [1 2 3 4 5]
     ^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> 
... value = eval(input("enter list:"))
enter list:[10,20,30]
>>> value
[10, 20, 30]
