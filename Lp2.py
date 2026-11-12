import numpy as np
import time
print('Squaring items of a list, have to use loop')
nums = [2,8,4,3,7]
for items in nums: #List can't do computational operation for all together
    print(items*2)

#Squaring of items is easier & quicker with array
print('\nSquaring items of an array')
nums_arr = np.array(nums)
print(nums_arr*2)

#Arrays are faster than lists in competiton
t1 = time.time()
I1 = [i for i in range(0,10000000)]#list
t2 = time.time()
print(f'Time for list, {t2-t1}')

t1 = time.time()
a1 = np.arange(0, 10000000)
t2 = time.time()

print(f'Time for array, {t2-t1}')

#in an array, mathmatical operations can be done easily & faster ex:
arr_1 = np.array([1,2,3])

a = arr_1 + 1

print(f'Array: {arr_1}')
print(f'Double the items:{a}')

n1 = np.array((4,6,2,9,1))
print(n1)
print(np.sort(n1),'\n')#sorting array

#Slicing
print('\n',n1[2:4])
print(n1[2:5])
print(n1[2:],'\n')

#When slicing if the first number isn't given it will automatically slice from 0
#And if the second number isn't given then the slice will end at the last index
'''The third number is the step value for the slicing, if it isn't given it will 
be 1'''
print(n1[1::])
