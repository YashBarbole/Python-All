# take var



def find_largest(nums_list):
    l = nums_list[0]
    for i in range(1, len(nums_list)):
        l = max(l, nums_list[i])
    return l

nums = int(input("Enter the number of elements: "))
nums_list = []
for i in range(nums):
    nums_list.append(int(input(f"Enter element {i+1}: "))) #explain this line- takes input from the user for each element and appends it to the list as an integer what is f-string
#f-string is a way to format strings in Python, allowing you to embed expressions inside string literals using curly braces {}. why i+1? 
#i+1 is used to display the element number starting from 1 instead of 0, making it more user-friendly.
#but python has 1 based indexing already 
#actually python has 0 based indexing, so i+1 is needed to show element numbers starting from 1.

print("Largest element:", find_largest(nums_list)) 



#tc is O(n) 
#sc is O(1)

#why and how tc and sc =o(1)
#tc is O(n) because we iterate through the entire list once to find the largest element.
#sc is O(1) because we only use a single variable to keep track of the largest element, regardless of the list size.

