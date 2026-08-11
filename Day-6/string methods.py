Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
s = 'hello'
'hello'.find("l")
2
s='pavan'
'pavan'.find("v")
2
s='team'
'team'.find("m")
3
a = 'good morning'
'good morning'.find('r')
7
'hello'.find('z')
-1
a="pavanprasad"
rfind('pavanpavan')
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    rfind('pavanpavan')
NameError: name 'rfind' is not defined. Did you mean: 'round'?
a='prasad'
a='prasad'
'prasad'.rfind('r')
1
'sonovision'.rfind('r')
-1
'sonovision'.rfind('v')
4
e='prasad'
e['a']
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    e['a']
TypeError: string indices must be integers, not 'str'
e='prasad'
'prasad'.index('e')
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    'prasad'.index('e')
ValueError: substring not found
e.index('s')
3
v="rajesh"
v.index('j')
2
"hello".rindex('l')
3
"priya".rindex('y')
3
v='satwika'
'satwika'.count('a')
2
'pavan'.startswith("pa")
True
v.startswith("sa")
True
n='karimullah'
n.endswith("ah")
True
m="pavan"
m.isalpha()
True
'chalapathi'.isalpha()
True
'pavan num'.isalpha()
False
"hello123'".isalnum()
False
"pavan".islower()
True
"   ".isspace()
True
'sonovision'.isupper()
False
"h  ".isspace()
False
"KARimullah".istitle()
False
'Karimullah'.istitle()
True
'_isidentifier'.isidentifier()
True
>>> '_pavan'.isidentifier()
True
>>> '*pavan'.isidentifier()
False
>>> "pavan".replace("p","b")
'bavan'
>>> v='pavan'
>>> v.replace("p","b")
'bavan'
>>> c='prasad'
>>> a="durga"
>>> table=str.maketrans('d')
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    table=str.maketrans('d')
TypeError: if you give only one argument to maketrans it must be a dict
>>> table=str.maketrans('d')
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    table=str.maketrans('d')
TypeError: if you give only one argument to maketrans it must be a dict
>>> a='durga'
>>> a.maketranse('abcdef','12345')
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    a.maketranse('abcdef','12345')
AttributeError: 'str' object has no attribute 'maketranse'. Did you mean: 'maketrans'?
>>> a='durga'
... a.maketranse('abcdef','123456')
SyntaxError: multiple statements found while compiling a single statement
>>> a='durga'
>>> a.maketranse('abcdef','123456')
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    a.maketranse('abcdef','123456')
AttributeError: 'str' object has no attribute 'maketranse'. Did you mean: 'maketrans'?
>>> a='prasad'
>>> a.maketrans('abcdef','123456')
{97: 49, 98: 50, 99: 51, 100: 52, 101: 53, 102: 54}
>>> a.translate('abcdef','123456')
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    a.translate('abcdef','123456')
TypeError: str.translate() takes exactly one argument (2 given)
>>> a.translate(c.maketrans('abcdef','123456'))
'pr1s14'
