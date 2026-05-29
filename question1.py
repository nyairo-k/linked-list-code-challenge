# Question:
# Given an array of integers. 
# Return an array, where the first element is the count of positive numbers and the second element is sum of negative numbers. 0 is neither positive nor negative. 
# If the input is an empty array or is null, return an empty array. 
# Example: For input [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15], you should return [10, -65].

def count_positives_sum_negatives(arr):
    # Check if array is empty or doesn't exist
    if arr == None or len(arr) == 0:
        return [] 
    
    # Set up our counter and our calculator total
    positive_count = 0
    negative_sum = 0
    
    # Look at each number in the array one by one
    for number in arr:
        if number > 0:
            # If it's positive, increase our count by 1
            positive_count = positive_count + 1
        elif number < 0:
            # If it's negative, add it to our running total
            negative_sum = negative_sum + number
            
    # Put our two final answers into a new array and return it
    return [positive_count, negative_sum]