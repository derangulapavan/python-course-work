Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
l=[1,2,3,4,,5]
SyntaxError: invalid syntax
l=[1,2,3,4,5]
l=[10,9,6,1,2,3,4]
l
[10, 9, 6, 1, 2, 3, 4]
id(1)
140726198846584
l.append(12)
l
[10, 9, 6, 1, 2, 3, 4, 12]
l.insert(1,13)
l
[10, 13, 9, 6, 1, 2, 3, 4, 12]
id(l)
1629841458752
l[3]
6
l[3]=60
l
[10, 13, 9, 60, 1, 2, 3, 4, 12]
l.pop()
12
l.pop(1)
13
l
[10, 9, 60, 1, 2, 3, 4]
l.remove(4)
l
[10, 9, 60, 1, 2, 3]
l.clear()
l
[]
id(1)
140726198846584
id(l)
1629841458752
del[1]
SyntaxError: cannot delete literal
del l[l]
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    del l[l]
TypeError: list indices must be integers or slices, not list
del l[1]
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    del l[1]
IndexError: list assignment index out of range
l
[]
l
[]
del l[1]
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    del l[1]
IndexError: list assignment index out of range
l=[1,2,3,4,5,6,7]
del l[1]
l
[1, 3, 4, 5, 6, 7]
del l[1]
l=[1,2,3,,4,5,6,7,10,12]
SyntaxError: invalid syntax
l=[1,2,3,4,5,6,10,12]
l.append(10)
l
[1, 2, 3, 4, 5, 6, 10, 12, 10]
l.insert(1,13)
l
[1, 13, 2, 3, 4, 5, 6, 10, 12, 10]
max(l)
13
min(l)
1
sorted(l)
[1, 2, 3, 4, 5, 6, 10, 10, 12, 13]
l
[1, 13, 2, 3, 4, 5, 6, 10, 12, 10]
l.reverse()
l
[10, 12, 10, 6, 5, 4, 3, 2, 13, 1]
l.sort()
l
[1, 2, 3, 4, 5, 6, 10, 10, 12, 13]
l.sort()
l
[1, 2, 3, 4, 5, 6, 10, 10, 12, 13]
l.sort(reverse=True)
l
[13, 12, 10, 10, 6, 5, 4, 3, 2, 1]
sum(l)
66
l=[1,2,3]
m=[1,2,3]
l
[1, 2, 3]
m
[1, 2, 3]
>>> n=l
>>> n.append(4)
>>> n
[1, 2, 3, 4]
>>> l
[1, 2, 3, 4]
>>> m=l.copy()
>>> m
[1, 2, 3, 4]
>>> m.append(10)
>>> m
[1, 2, 3, 4, 10]
>>> l
[1, 2, 3, 4]
>>> all([0,'',[],(),set(),{},False])
False
>>> all([l,'',[],(),set(),{},False])
False
>>> any([l,'',[],(),set(),{},False])
True
>>> l
[1, 2, 3, 4]
>>> l.index(2)
1
>>> l.index(5)
Traceback (most recent call last):
  File "<pyshell#69>", line 1, in <module>
    l.index(5)
ValueError: list.index(x): x not in list
>>> l
[1, 2, 3, 4]
>>> l.count(5)
0
>>> l=[[1,2,3,4],[5,6,7,8]]
>>> l[0]
[1, 2, 3, 4]
>>> l[1]
[5, 6, 7, 8]
>>> l[0][2]
3
>>> l[1][3]
8
>>> l[-1][-1]
8
>>> #tuple operations
