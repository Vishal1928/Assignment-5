# Creates a list of numbers from 1 to 10.
# Extracts the first five elements from the list.
# Reverses these extracted elements.
# Prints both the extracted list and the reversed list


original_list =[1,2,3,4,5,6,7,8,9,10]
print("Original list: ",original_list)
first_five = [original_list[i] for i in range(5)]
print("First Five number extract: ",first_five)
reverse_five = list(reversed(first_five))
print("After reverse: ",reverse_five)