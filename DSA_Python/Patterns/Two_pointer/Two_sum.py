# soln for two sum:
def two_sum(arr: list[int], target: int):
    arr.sort()  # Sort the array to use the two-pointer technique
    left, right = 0, len(arr) - 1  # Initialize two pointers

    while left < right:
        current_sum = arr[left] + arr[right]  # Calculate the sum of the two pointers
        if current_sum == target:  # Check if the sum matches the target
            return [arr[left], arr[right]]  # Return the pair that sums to the target
        elif (
            current_sum < target
        ):  # If the sum is less than the target, move the left pointer to the right
            left += 1
        else:  # If the sum is greater than the target, move the right pointer to the left
            right -= 1

    return []  # Return an empty list if no pair is found


# two sum with duplicates in arr bu tin soln we dont want duplicate pair
# what does this code do

# It finds all unique pairs in the array that sum up to the target, including duplicates.
#  but we dont want duplicates make another soln that has no duplicate pairs in the result.
# now explain what does below code do


def two_sum_with_duplicates(arr: list[int], target: int):
    arr.sort()  # Sort the array to use the two-pointer technique
    left, right = 0, len(arr) - 1  # Initialize two pointers
    result = []

    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == target:
            result.append([arr[left], arr[right]])
            left += 1
            right -= 1
            while left < right and arr[left] == arr[left - 1]:
                left += 1
            while left < right and arr[right] == arr[right + 1]:
                right -= 1
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return result


# que is to return indices give code below
def two_sum_indices(arr: list[int], target: int):
    lookup = {}
    for i, num in enumerate(arr):
        if target - num in lookup:
            return [lookup[target - num], i]
        lookup[num] = i
    return []


# explain what is lokuip enumerate
# lookup is a dictionary used to store the indices of the elements we have seen so far.
# enumerate is a built-in function that returns both the index and the value of each element in the array during iteration.
# In this code, enumerate allows us to keep track of the current index `i` while iterating through the array `arr`, which is necessary to return the indices of the two numbers that sum to the target.
# The lookup dictionary stores the indices of the numbers we have seen so far, so when we find a number that, together with a previously seen number, sums to the target, we can quickly retrieve the index of that previously seen number.


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        dic = {}
        n = len(nums)

        for i in range(n):
            dic[nums[i]] = i
        for i in range(n):
            comp = target - nums[i]

            if comp in dic and dic[comp] != i:
                return [i, dic[comp]]

        return []

    # explain the above code
    # The above code defines a class Solution with a method twoSum that finds the indices of two numbers in the list nums that add up to the target.
    # It first creates a dictionary dic to store the indices of the elements in nums.
    # The first for loop populates the dictionary with the elements of nums as keys and their indices as values.
    # The second for loop iterates through the elements of nums, calculating the complement comp needed to reach the target.
    # If the complement exists in the dictionary and is not the same as the current index, it returns the pair of indices [i, dic[comp]].
    # If no such pair is found after checking all elements, it returns an empty list.
    # This approach ensures that we find the indices of the two numbers that sum to the target efficiently using a single pass dictionary lookup.
