Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> c='string.py'
>>> c.startswith('str')
True
>>> c.startswith('python')
False
>>> c.ends with('py')
SyntaxError: invalid syntax
>>> c.endswith('py')
True
>>> c.isslower()
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    c.isslower()
AttributeError: 'str' object has no attribute 'isslower'. Did you mean: 'islower'?
>>> c.islower()
True
>>> c.is upper()
SyntaxError: invalid syntax
>>> c.isupper()
False
>>> 'PYTHONV13'.isupper()
True
>>> c.isalpha()
False
>>> c.isalnum()
False
>>> 's123'.isalnum()
True
>>> 's.123'.isalnum()
False
>>> 'h      '.isspace()
False
>>> "       ".isspace()
True
>>> 'this is title'.istitle()
False
>>> 'This Is
SyntaxError: unterminated string literal (detected at line 1)
>>> 'This Is Title'.istitle()
True
>>> l=[]
>>> l=list()
>>> l=[1,12.3,2+3j,'str',[1,2,3],(1,2,3),{1,2,3},{1:1,1:2,2:1,2:2]
...    
SyntaxError: closing parenthesis ']' does not match opening parenthesis '{'



l=[1,2,3,4,5,6]
   
l=[1,2,3,4,5]
   
,=[2,3,4,,5,,6]
   
SyntaxError: invalid syntax
l=[1,2,3,4,5]
   
m=[8,7,6,9]
   
l+m
   
[1, 2, 3, 4, 5, 8, 7, 6, 9]
m*3
   
[8, 7, 6, 9, 8, 7, 6, 9, 8, 7, 6, 9]
l[3]
   
4
l[-4]
   
2
1[1:]
   
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    1[1:]
TypeError: 'int' object is not subscriptable
1[-1]
   
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    1[-1]
TypeError: 'int' object is not subscriptable
1[1:]
   
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    1[1:]
TypeError: 'int' object is not subscriptable
l
   
[1, 2, 3, 4, 5]
1[3]
   
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    1[3]
TypeError: 'int' object is not subscriptable
l[3]
   
4
l[1:]
   
[2, 3, 4, 5]
