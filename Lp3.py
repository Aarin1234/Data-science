import numpy as np
multi_array = np.array( [[1,2,3], [4,5,6], [7,8,9]])
print(multi_array,'\n')

#syntax: (multi_array[start_row: end_row, start_column: end_column])
print(f'multi array[0:1, 0:1] = {multi_array[0:1, 0:1]}')

#Display the last 2 items of each row
print(f'last 2 items of each row:\n {multi_array[0:3, 1: 3]}\n')

#Display [5,6] from multi_array
print(f'Display [5,6] only: \n {multi_array[1:2, 1:3]}\n')

#display[9] from multi_array
print(f'Display [9] only:\n{multi_array[2:3, 2:3]}')


#Printing the first row of multi array
print(f'1 row:\n {multi_array[0:1]}')

#Create a matrix of 7*7 & take out the middle 3*3 
#cross section out of 7*7 matix
matrix = [[(i*7) + j + 1 for j in range(7)] for i in range(7)]

print("Original 7x7 Matrix:")
for row in matrix:
    print(row)


#Extracting middle 3x3 section

start = 2
end = 5
middle_3x3 = [row[start:end] for row in matrix[start:end]]
print("\nMiddle 3x3 Matrix:")
for row in middle_3x3:
    print(row)

#select all even elements from an numpy array

list_num = [1,2,3,4,5,6,7,8,9]

k = np.array(list_num)
print('\n',k)

even_array = k[k%2==0]
print(f'Even nums: {even_array}')
