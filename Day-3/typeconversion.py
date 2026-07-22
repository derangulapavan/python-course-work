Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a =10
float
<class 'float'>
a= 10
float(a)
10.0
complex(a)
(10+0j)
str(a)
'10'
list(a)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    list(a)
TypeError: 'int' object is not iterable
tuple(A)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    tuple(A)
NameError: name 'A' is not defined. Did you mean: 'a'?
tuple(a)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    tuple(a)
TypeError: 'int' object is not iterable
set(a)
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    set(a)
TypeError: 'int' object is not iterable
dict(a)
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    dict(a)
TypeError: 'int' object is not iterable
bool(a)
True
a = 10.97
int(a)
10
complex(a)
(10.97+0j)
str(a)
'10.97'
list(a)
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    list(a)
TypeError: 'float' object is not iterable
tuple(a)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    tuple(a)
TypeError: 'float' object is not iterable
set(a)
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    set(a)
TypeError: 'float' object is not iterable
dict(a)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    dict(a)
TypeError: 'float' object is not iterable
bool(a)
True
a = 1+2j
a
(1+2j)
int(a)
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    int(a)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
b = 3+4j
type(b)
<class 'complex'>
int(b)
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    int(b)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
float(b)
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    float(b)
TypeError: float() argument must be a string or a real number, not 'complex'
str(b)
'(3+4j)'
list(b)
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    list(b)
TypeError: 'complex' object is not iterable
tuple(b)
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    tuple(b)
TypeError: 'complex' object is not iterable
set(b)
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    set(b)
TypeError: 'complex' object is not iterable
dict(b)
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    dict(b)
TypeError: 'complex' object is not iterable
>>> bool(b)
True
>>> c="string"
>>> 
>>> c
'string'
>>> c= "codegnan"
>>> c
'codegnan'
>>> int(c)
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    int(c)
ValueError: invalid literal for int() with base 10: 'codegnan'
>>> float(c)
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    float(c)
ValueError: could not convert string to float: 'codegnan'
>>> complex(c)
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    complex(c)
ValueError: complex() arg is a malformed string
>>> list(c)
['c', 'o', 'd', 'e', 'g', 'n', 'a', 'n']
>>> tuple(c)
('c', 'o', 'd', 'e', 'g', 'n', 'a', 'n')
>>> set(c)
{'c', 'e', 'a', 'g', 'd', 'n', 'o'}
>>> dict(c)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    dict(c)
ValueError: dictionary update sequence element #0 has length 1; 2 is required
>>> bool(c)
True
>>> list = [1,2,3,4,5, "pavan", "998","9,2,3"]
>>> list
[1, 2, 3, 4, 5, 'pavan', '998', '9,2,3']
>>> l = [1,2,3,4,5, "pavan", "998","9,2,4"]
>>> int(l)
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    int(l)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
