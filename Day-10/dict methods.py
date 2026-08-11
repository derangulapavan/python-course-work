Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
data = {'name':'sajid','batch':63,'course':'PFS'}
data['name']
'sajid'
data['batch']
63
data['course']
'PFS'
data.get('age','key is not present')
'key is not present'
data['batch']=64
data
{'name': 'sajid', 'batch': 64, 'course': 'PFS'}
data.get('course','key is not present')
'PFS'
data['skills']=['python','mysql','flask']
data
{'name': 'sajid', 'batch': 64, 'course': 'PFS', 'skills': ['python', 'mysql', 'flask']}
data['age']=21
data
{'name': 'sajid', 'batch': 64, 'course': 'PFS', 'skills': ['python', 'mysql', 'flask'], 'age': 21}
data.update({'phone':7288806559,'email:'pavan@gmail.com})
SyntaxError: ':' expected after dictionary key
data.update({'phone':7288806559,'email:'pavan@gmail.com'})
             
SyntaxError: unterminated string literal (detected at line 1)
data.update({'phone':7288806559,'email':'pavan@gmail.com'})
             
data
             
{'name': 'sajid', 'batch': 64, 'course': 'PFS', 'skills': ['python', 'mysql', 'flask'], 'age': 21, 'phone': 7288806559, 'email': 'pavan@gmail.com'}
data
             
{'name': 'sajid', 'batch': 64, 'course': 'PFS', 'skills': ['python', 'mysql', 'flask'], 'age': 21, 'phone': 7288806559, 'email': 'pavan@gmail.com'}
data.pop('age')
             
21
data.pop('phno')
             
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    data.pop('phno')
KeyError: 'phno'
data.pop('phone')
             
7288806559
del data['name']
             
data
             
{'batch': 64, 'course': 'PFS', 'skills': ['python', 'mysql', 'flask'], 'email': 'pavan@gmail.com'}
data.popitem()
             
('email', 'pavan@gmail.com')
data
             
{'batch': 64, 'course': 'PFS', 'skills': ['python', 'mysql', 'flask']}
data.popitem()
             
('skills', ['python', 'mysql', 'flask'])
data.clear()
             
data
             
{}
data.keys()
             
dict_keys([])
data = {'name':'sajid','batch':63,'course':'PFS'}
             
data = {'name': 'sajid', 'batch': 64, 'course': 'PFS', 'skills': ['python', 'mysql', 'flask'], 'age': 21, 'phone': 7288806559, 'email': 'pavan@gmail.com'}
             
data
             
{'name': 'sajid', 'batch': 64, 'course': 'PFS', 'skills': ['python', 'mysql', 'flask'], 'age': 21, 'phone': 7288806559, 'email': 'pavan@gmail.com'}
data.keys()
             
dict_keys(['name', 'batch', 'course', 'skills', 'age', 'phone', 'email'])
data.values()
             
dict_values(['sajid', 64, 'PFS', ['python', 'mysql', 'flask'], 21, 7288806559, 'pavan@gmail.com'])
data.items()
             
dict_items([('name', 'sajid'), ('batch', 64), ('course', 'PFS'), ('skills', ['python', 'mysql', 'flask']), ('age', 21), ('phone', 7288806559), ('email', 'pavan@gmail.com')])
sorted(data)
             
['age', 'batch', 'course', 'email', 'name', 'phone', 'skills']
sorted(data,reverse=true)
             
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    sorted(data,reverse=true)
NameError: name 'true' is not defined. Did you mean: 'True'?
sorted(data,reverse=True)
             
['skills', 'phone', 'name', 'email', 'course', 'batch', 'age']
['age', 'batch', 'course', 'email', 'name', 'phone', 'skills']
             
['age', 'batch', 'course', 'email', 'name', 'phone', 'skills']
max(data)
             
'skills'
min(data)
             
'age'
data['age']
             
21
data.get('age')
             
21
data
             
{'name': 'sajid', 'batch': 64, 'course': 'PFS', 'skills': ['python', 'mysql', 'flask'], 'age': 21, 'phone': 7288806559, 'email': 'pavan@gmail.com'}
>>> data.setdefault('name','')
...              
'sajid'
>>> data
...              
{'name': 'sajid', 'batch': 64, 'course': 'PFS', 'skills': ['python', 'mysql', 'flask'], 'age': 21, 'phone': 7288806559, 'email': 'pavan@gmail.com'}
>>> len(data)
...              
7
>>> all(data)
...              
True
>>> any(data)
...              
True
>>> data
...              
{'name': 'sajid', 'batch': 64, 'course': 'PFS', 'skills': ['python', 'mysql', 'flask'], 'age': 21, 'phone': 7288806559, 'email': 'pavan@gmail.com'}
>>> a={1:1,2:2}
...              
>>> b=a
...              
>>> b[3]=3
...              
>>> a
...              
{1: 1, 2: 2, 3: 3}
>>> b
...              
{1: 1, 2: 2, 3: 3}
>>> c=a.copy()
...              
>>> c[4]=4
...              
>>> c
...              
{1: 1, 2: 2, 3: 3, 4: 4}
>>> a
...              
{1: 1, 2: 2, 3: 3}
>>> d=dict.fromkeys(["a","b"],0)
...              
>>> d
...              
{'a': 0, 'b': 0}
