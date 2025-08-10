#let's import numpy and name it as np
import numpy as np

#let's create a 1D array
nums = [1,2,3,5]# normal python list
#let's convert to numpy array
arr = np.array(nums)
print(arr)
#======================================================================================================
#let's create a 2D array (matrix)
#create a nested list 
row_1 = [2,4,5]
row_2 = [0,5,7]
nested_list = [row_1, row_2]
Matrix = np.array(nested_list)
print(Matrix)
#======================================================================================================
#create an array of zeros
zeros = np.zeros((3,7)) # 3 for rows 7 for colums
#create an array of ones
ones = np.ones((3,7))
#create an array with linearly spaced values
array_with_linearly_spaced_values = np.linspace(0,100,25)
#np.linspace(0,100,25) means numbers 25 numbers from 0 to 100 that are evenly spaced
#this is useful when ploting graphs for visualization
print(array_with_linearly_spaced_values)

#1D array indexing and slicing
vector = np.array([2,4,5,7,6,4,7,8])# refere to your list indexing and slicing in python
#GET FIRST ELEMENT
vector[0]
#GET LAST ELEMENT
vector[-1]
#get 1st 3 elemennts
vector[0:4] # abi :)
#==============================================================================================================
#2D array indexing and slicing
"""
this is useful when you are give a data set which is a 2D array
to seperate the independent features from the dependent features you will need to 
do some array indexing and slicing

"""
#mini-dataset
header = ["height","size","prize","stock"]
r1 =[29,34,100,1]
r2 = [20,20,80,0]
r3 = [10,4000,20000,0]
data=[header,r1,r2,r3]
data_set = np.array(data)
print(data_set)
# to extract only the first-two columns with their data
x = data_set[:,:2]
print(x)
'''
so when i say data_set[:,:2] what do i mean
inside the square bracket -> [a:b, c:d] 
let me explain
======= a : is the starting row
======= b : is the ending row exclusive
=============   WE HAVE A SEPERATING COMMA =============
======= c : is the starting column
======= d : is ? i leave that for you to figure out 
'''

#mathematical operations
# element-wise operations
a = np.array([1,4,65,7,6])
#elemen-wise addition
a1 = a + 1 
print(a1)
#same for ( - , /, * )
# we can also do pair addition,multiplcation,subtraction and division for
# two array of same shape
n = np.array([2,4,5,6])
m = np.array([5,5,6,8])
print(f"pair-wise addition ::{n + m}")
print(f"pair-wise subtraction ::{n - m}")
print(f"pair-wise multiplication ::{n + m}")
print(f"pair-wise division ::{n / m}")
print(f"pair-wise exponentiation ::{pow(m,n)} ")
'''
you will create 2 matrices and try these operations
'''

#some useful functions
scores = np.array([1,3,4,6,87,5,7,8,8,9,7,6,5,5,87,9,9,9,6,8])
frequencies = np.array([3,4,6,7,4,76,8,4,5,2,1,3,5,34,9,0,4,3,3,3])
#let's do some descriptive statistics
#.1 how to find average
average = np.mean(scores)
print(average)
#.2 how to find standard deviation
std = np.std(scores)
print(std)
#.3 we can also calculate dot product 
dot_product = np.dot(scores,frequencies)
print(dot_product)
'''
there are other useful functions like
np.matmul() : for matrix multiplication
np.sum()  : for adding all entries in a array
np.min(),np.max,np.argmax, np.cos() ,np.sin() ....etc
......

'''
#SHAPE MANIPULATION
#1.CREATE A 1D ARRAY 
arr_1d = np.zeros(9)
#TO GET THE SHAPE
print("shapeof arr_1d ",arr_1d.shape)
reshaped_array = arr_1d.reshape(3,3)
reshaped_array2 = arr_1d.reshape(9,1)
print(arr_1d)
print(reshaped_array)
print(reshaped_array2.shape)
#2.you can also do transpose 
'''
transpose is like switching from portrait to landscape

'''
M = np.array([[1,9,4],[0,3,5]])
#to get M transpose
transpose_of_M = M.T
print(f"{M}\n{transpose_of_M}")


