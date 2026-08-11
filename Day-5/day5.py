Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a,b,c = list(map(int,input().split()))
1 2 3
a
1
b
2
c
3
email,password=input("enter the email and password:").split()
enter the email and password:derangulapavn58@gmail.com 7654321
email
'derangulapavn58@gmail.com'
password
'7654321'
a,b,c=list(map(int,input("eneter the a b c:").split()))
eneter the a b c:pavan karthik sandeep
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    a,b,c=list(map(int,input("eneter the a b c:").split()))
ValueError: invalid literal for int() with base 10: 'pavan'
a,b,c=list(map(int,input('enter the values:').split()))
enter the values:50 90 70
a
50
b
90
c
70
email,password=input().split()
pavan 87654
email
'pavan'
password
'87654'
name,marks,subject=input().split
pavan 60 python
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    name,marks,subject=input().split
TypeError: cannot unpack non-iterable builtin_function_or_method object
name,marks,subject=input().split()
pavan70 python
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    name,marks,subject=input().split()
ValueError: not enough values to unpack (expected 3, got 2)
name,marks,subject=tuple(input()).split()
pavan 80 python
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    name,marks,subject=tuple(input()).split()
AttributeError: 'tuple' object has no attribute 'split'
name,marks,subject=tuple(input()).split()
print(name)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    name,marks,subject=tuple(input()).split()
AttributeError: 'tuple' object has no attribute 'split'
data=eval(input("enter the list"))
enter the list9765
data
9765
data
9765
data=eval(input("enter the list"))
enter the list[09876]
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    data=eval(input("enter the list"))
  File "<string>", line 1
    [09876]
     ^
SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers

data=eval(input("enter the list"))
enter the list[1,2,3,4,5]
data
[1, 2, 3, 4, 5]
values=eval(input())
(1,2,3,4,5)
values
(1, 2, 3, 4, 5)
machine=eval(input())
set{1,8,9,5,6}
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    machine=eval(input())
  File "<string>", line 1
    set{1,8,9,5,6}
    ^^^
SyntaxError: invalid syntax. Did you mean 'assert'?
data=eval(input())
{1,2,3,4,5,6,7}
data
{1, 2, 3, 4, 5, 6, 7}
machine=eval(input())
{1:3,4:7,8:9}
machine
{1: 3, 4: 7, 8: 9}
keyvalues=eval(input())
{name:'pavan',age:23,course:'python'}
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    keyvalues=eval(input())
  File "<string>", line 1, in <module>
    __import__('idlelib.run').run.main(True)
NameError: name 'name' is not defined
keyvalues=eval(input())
{'name':'pavan','age':'23','course':'python'}
SyntaxError: multiple statements found while compiling a single statement
keyvalues=eval(input()).split()
{'name':'pavan','age':'23','course':'python'}
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    keyvalues=eval(input()).split()
AttributeError: 'dict' object has no attribute 'split'
name=eval(input())
"pavan"
name
'pavan'
list(name)
['p', 'a', 'v', 'a', 'n']
tuple(name)
('p', 'a', 'v', 'a', 'n')
set(name)
{'n', 'v', 'a', 'p'}
dict(name)
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    dict(name)
ValueError: dictionary update sequence element #0 has length 1; 2 is required
e=eval(input())
true
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    e=eval(input())
  File "<string>", line 1, in <module>
    __import__('idlelib.run').run.main(True)
NameError: name 'true' is not defined. Did you mean: 'True'?
e=eval(input())
True
e
True
s='pavan'
s
'pavan'
'pavan+pfs'
'pavan+pfs'
'pavan*pfs'
'pavan*pfs'
'ganesh+blackfilter'
'ganesh+blackfilter'
'ganesh'+'blackfilter'
'ganeshblackfilter'
'pavan'*30
'pavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavanpavan'
#indexing
s='pavan'
s[3]
'a'
s='karthik'
s[4]
'h'
s[6]
'k'
s[7]
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    s[7]
IndexError: string index out of range
s[5]
'i'
s[-3]
'h'
s[-4]
't'
s[-9]
Traceback (most recent call last):
  File "<pyshell#63>", line 1, in <module>
    s[-9]
IndexError: string index out of range
s[-7]
'k'
>>> #slicing s[start
+
>>> #slicing s[start:end+1:step]
>>> #s[0:1len:1]
>>> names='pavan karthik ganesh karim siva'
>>> names[0:5]
'pavan'
>>> names[0:4]
'pava'
>>> names[:5]
'pavan'
>>> names[6:13]
'karthik'
>>> names[14:20]
'ganesh'
>>> names[21:26]
'karim'
>>> names[31:]
''
>>> names[27:]
'siva'
>>> names[-1:-8]
''
>>> names[-1:-4]
''
>>> #negitave slicing
>>> #reverse order
>>> names[-1:-4-1]
''
>>> names[-1:-4:-1]
'avi'
>>> names[-1:-5:-1]
'avis'
>>> 'avis'
'avis'
>>> names[-6:-11:-1]
'mirak'
>>> names[-7:-13:-1]
'irak h'
>>> names[-7:-15:-1]
'irak hse'
>>> names[::-1]
'avis mirak hsenag kihtrak navap'
>>> names[::2]
'pvnkrhkgns ai ia'
