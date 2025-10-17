'''
def get_data(*data):
    print(data)

get_data(2,3,1,4,5)
'''
'''
def profile(name,age):
     print("my name is ",name, "age is",age)

profile("sravana", 20)
'''
'''
def profile(name="sravana",age=20):
    print("my name is",name,"age is",age)
profile()
'''
'''
def fact(n):
    if n==1:
        return 1
    else:
            return n*fact(n-1)
#5*fact(4)4* fact(3)3* fact(2)2*fact(1)

print(fact(5))
'''
'''
def reverse_string():
    string="apple"
    print(string[::-1])
reverse_string()
'''
'''
exp= lambda x,y,z : x+y+z
print(exp(5,5,5))
'''
'''
exp=lambda x:x**3
print(exp(3))
'''
'''
lst=[1,2,3,4,5]
odds=list(filter(lambda x:x%2==1,lst))
print(odds)
'''
lst=[10,11,12,13,14,15]
even=list(filter(lambda x:x%2==0,lst))
print(even)

