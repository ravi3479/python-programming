square =lambda x: x*x
add = lambda x,y:x+y
list1=[1,2,3,4,5]
list2=[4,5,6,1,8]

print(list(map(square,list1)))
print(list(map(square,list2)))
print(list(map(add,list1,list2)))
