list1=[1,2,3,4,5,6,7,8,9]
list2=[1,3,5,7]
result= zip(list1,list2)
print(list(result))
result= zip(list1,list2[::-1])
print(list(result))
new_dict={str(x):x**2 for x in list1}
print(new_dict)