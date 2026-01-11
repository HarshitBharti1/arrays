import array as arr

#create array
array_num = arr.array('i', [1, 3, 5, 3, 7, 9, 3, 3, 3, 3, 4])
print("Original array: "+str(array_num))

#count number of occurrences
print("Numbers of occurrences in the number 3 in the said array: "+str(array_num.count(3)))

#reverse array
array_num.reverse()
print("Reverse the order of the items: ")
print(str(array_num))