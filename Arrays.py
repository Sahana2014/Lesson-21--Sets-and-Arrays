import array as arr

array_num = arr.array('i', [1, 3, 5, 3, 7, 9, 3])
print("Original array: " +str(array_num))

print("Array after removing first occurrence of 3: ")
array: "+str(array_num.count(3))" # type: ignore

array_num.reverse()
print("Reversed array: ")
print(str(array_num))