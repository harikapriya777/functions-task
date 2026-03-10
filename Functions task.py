#slitbill()
'''def splitbill():
    a=int(input("enter the total no.of friends"))
    b=int(input("enter the amount"))
    print("the bill is",b//a)
splitbill()'''

'''def splitbill():
    a=int(input("enter the total no.of friends"))
    b=int(input("enter the amount"))
    c=b//a
    print("perhead bill is{}".format(b//a))
    print(f"the bill is {b//a}")
splitbill()'''


#keyword and positional arguments
'''def Details(id,name,mailid):
    id=10
    name="harika"
    mailid="harika@gmail.com"
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")'''

'''def Details(id,name,mailid):
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details(id=20,name="harika",mailid="h@gmail.com")
Details(id=30,name="taruni",mailid="t@gmail.com")
Details(40,"simhadri","s@gmail.com")
Details("chandana","c@gmail.com",50)
Details(name="jyoshnavi",mailid="j@gmail.com",id=60)'''

#default arguments
'''def Grocery(item,price):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("sugar",100)'''

'''def Grocery(item,price=200):
    print("item is %s" %item)
    print("price is %d" %price)
Grocery("Dhal")'''


'''def Grocery(item="ghee",price):
    print("item is %s" %item)
    print("price is %d" %price)
Grocery(500)'''
#here it gives error bcz non-def argument follows def argument


#task bakery

'''def Grocery(cake_name,price,Quantity):
    print("item is %s" %cake_name)
    print("price is %d" %price)
    print("quantity is %s" %Quantity)
Grocery("black currrent",700,"1kg")'''

#* argumets:- * is used to unpack the elements
'''a=[1,2,3,4,5,6,7,8]
print(a)
print(*a)'''

'''b=(2,3,4,5,6,7,8,9)
print(b)
print(*b)
print(type(b))'''

'''c={4,5,6,7,8,9}
print(c)
print(*c)
print(type(c))'''


'''d={"year":2026,"month":3}
print(d)
print(*d)
print(type(d))'''


'''a,b,c=2,3,4,5,6,7,8,9
print(a)
print(b)
print(c)'''
#here it will gives error because for three variables we need to take only two elements


'''a,*b,c=2,3,4,5,6,7,8,9
print(a)
print(*b)
print(c)'''

'''a,b,c="codegnan"
print(a)
print(b)
print(c)'''
#same error variables and elements should be equal. However by using * we can rectify this error

'''a,b,*c="codegnan"
print(a)
print(b)
print(*c)'''


















