
''''grater = lambda a,b: a if a>b else b
print(grater(12,13))
print(grater(12,30))
print(grater(12,34))
print(grater(12,34))

wish = lambda name : f'welcome to the course{name}'
print(wish("pfs"))
print(wish("pavan"))
print(wish("sajid"))
print(wish("munna"))


iseven=lambda n: 'even' if n%2==0 else 'odd'

print(iseven(12))

avg = lambda a,b,c:(a+b+c)/3
print(avg(4,5,6))
print(avg(30,26,16))'''

'''domain = lambda mail:(mail.split('e')[-1]).split('.')[0]
print(domain('pavan@gmail.com'))
print(domain('pavan@gmail.com'))
print(domain('pavan@gmail.com'))
print(domain('pavan@gmail.com'))'''


'''get = lambda price:price+price*0.18

print(get(1000))
print(get(5000))
print(get(8000))'''

'''prices = [678,8976,3467,124,123,1000,3000]
res = list(map(lambda price:price+price*0.18,prices))
print(res)'''

'''names =['pavan','karthik','sriram','lohith','benarajii']
res = list(map(lambda name: name.title(),names))
print(res)
'''
'''prices = [3578,9087,3467,8965,223,1000,3000]
res = list(map(lambda price: price-price*0.3,prices))
print(res)
'''

'''prices = [3578,9087,3467,8965,223,1000,3000]
res = list(map(lambda  price: price%1=0,prices))
print(res)'''

'''names = {'pavan','abdul','dheeraj','karthik','avinash'}
res = list(filter(lambda name:len(name)>5,names))
print(res)'''

names = {'pavan','abdul','dheeraj','karthik','avinash'}
res = list(lambda res,1: res+' +1,names')
print(res)

