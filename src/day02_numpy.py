from traceback import print_tb

import numpy
import numpy as np

# a = np.array([1,2,3])
# print(a)
#
# b = np.array([[2,3,5,6], [7,4,3,6]])
#
# print(b)
# print(b.ndim)
# print(b.shape)
# print(b.size)
# print(b.dtype)
# print(b.itemsize)


# a = np.array([[1,2,3,4,5,6,7], [8,9,10,11,12,13,14]])
# print(a[1, ::2])

# arr = np.array([1, 2, 3, 4])
# newarr = arr.astype('f')
#
# print(newarr)
#
# print(arr.dtype)


# check = np.full((4,5),99)
#
#
# full_like = np.full_like(arr, 10)
# print(full_like)

# rannum = np.random.rand(5, 4)
# print(rannum)

# arr = np.array([1, 2, 3])
# r1 = np.repeat(arr, 3, axis =0)
# print(r1)

# a = np.array([90, 2, 3, 4])
#
# print(np.cos(a))



# a = np.ones((2,3))
# b = np.full((3,2), 2)
#
# print(b)
# print(a)
#
# c = np.matmul(a, b)
# print(c)


# d = numpy.identity(3, dtype=int)
# need to check
# print(np.linalg.det(c))


# a = np.array([[1,2,3],[4,5,6]])
#
# print(np.min(a, axis=1))
# print(np.max(a , axis=1))



before = np.array([[1,3,4,5,9,39], [5,6,7,8,9,11]])
# need to check
after = before.reshape(4,3)
print(before)
print(after)
