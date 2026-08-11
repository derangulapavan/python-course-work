Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
b=10
b=10
b
10
a=5
b=10
c=a+b
a
5
b
10
9%2
1
2**3
8
9%3
0
4**2
16
5*3
15
a==20
False
a==10
False
a=30
b=70
a==b
False
a<b
True
a>b
False
a<=b
True
a>=b
False
a==b
False
a!=b
True
assaignment operatores:
    
SyntaxError: invalid syntax
c=10
c=c+20
c
30
c=c+10
c
40
c+=10
c
50
c=-*40
SyntaxError: invalid syntax
SyntaxError: invalid syntaxc
SyntaxError: invalid syntax

 
c -=2
c
48
c+=2
c
50
c**=2
c
2500
c%=7
c
1
c%%=25
SyntaxError: invalid syntax
c%=25
c
1
c/2
0.5
c/=2
c
0.5

"""relational operators"""
'relational operators'
a=2020
b=30

a
2020
b
30
a=20
b=10
a>b and a<b
False
a<b and a>b
False
n%2==0 and n%3==0
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    n%2==0 and n%3==0
NameError: name 'n' is not defined
n%2==0 or n%3==0
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    n%2==0 or n%3==0
NameError: name 'n' is not defined
n=10
n%2===0 and n%3==0
SyntaxError: invalid syntax
n%2==0 and n%3==0
False
n%2==0 or n%3==0
True
#str list tuple set dict
s='codegnan'
'e' in s
True
'f' not in s
True
'z' in s
False
'f' not in s
True
'o' not in s
False
l=[1,2,3,4]
4 in l
True
3 in l
True
2 in 1
Traceback (most recent call last):
  File "<pyshell#76>", line 1, in <module>
    2 in 1
TypeError: argument of type 'int' is not a container or iterable
6 in l
False
8 not in l
True
t=(1,2,3,4)
"t" in 1
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    "t" in 1
TypeError: argument of type 'int' is not a container or iterable
2 in t
True
3 in t
True
o in t
Traceback (most recent call last):
  File "<pyshell#83>", line 1, in <module>
    o in t
NameError: name 'o' is not defined
0 in t
False
0 not in t
True
1 in t
True
1 not in t
False
d = {'name':'abdul','batch':89,'course':'python' 'age':23}
SyntaxError: invalid syntax
d = {'name':'abdul','batch':89,'course':'python','age':23}
89 in d
False
age not in d
Traceback (most recent call last):
  File "<pyshell#91>", line 1, in <module>
    age not in d
NameError: name 'age' is not defined
l=[1,2,3,4,5]
m=[1,2,3,4]
id(1)
140725779219576
id(m)
2486949643904
l is m
False
n =1
id (n)
140725779219576
l is n
False
s='codegnan course'
s
'codegnan course'
id(s)
2486949841136
s={1,2,3,416}
id{s}
SyntaxError: invalid syntax
id{s}
SyntaxError: invalid syntax
id[s]
Traceback (most recent call last):
  File "<pyshell#107>", line 1, in <module>
    id[s]
TypeError: 'builtin_function_or_method' object is not subscriptable
id(s)
2486949339296
s.add(5)
s
{416, 1, 2, 3, 5}
id(s)
2486949339296
l =[1,2,3,4]
id(1)
140725779219576
9&10
8
9|10
11
9^10
3
>>> 8>>2
2
>>> 8<<2
32
>>> 8>>3
1
>>> a=10
>>> b=10.3
>>> c='codegnan'
>>> print(a,b,c)
10 10.3 codegnan
>>> print("a value is ",a)
a value is  10
>>> print("a value is",a,"| b value is",b,'|c value is',c)
a value is 10 | b value is 10.3 |c value is codegnan
>>> print(a,b,c)
10 10.3 codegnan
>>> print(a,b,c,sep='')
1010.3codegnan
>>> print(a,b,c,sep='\n')
10
10.3
codegnan
>>> print(a,b,c,sep='\t')
10	10.3	codegnan
>>> print(a,b,c,sep='\t',end='@')
10	10.3	codegnan@
>>> print(a,b,c,sep='\t',end='\n\n')
10	10.3	codegnan

>>> print(f 'z={a}
...       
SyntaxError: unterminated string literal (detected at line 1)
>>> 
>>> print(f"a={a} b={b} c={c}")
...       
a=10 b=10.3 c=codegnan
>>> printf("a value is {a} |b value is{b} |c value is{c}")
...       
Traceback (most recent call last):
  File "<pyshell#135>", line 1, in <module>
    printf("a value is {a} |b value is{b} |c value is{c}")
NameError: name 'printf' is not defined. Did you mean: 'print'?
>>> print("a value is {a} |b value is{b} |c value is{c}")
...       
a value is {a} |b value is{b} |c value is{c}
