# def reverse_string_manual(s):
#     # Initialize an empty string to store the reversed characters
#     reversed_str = ""
#     # Loop backwards through the indices of the input string
#     # Start at the last index (len(s) - 1), go down to -1 (exclusive), stepping by -1
#     for i in range(len(s) - 1, -1, -1):
#         # Concatenate the character at the current index to the result string
#         reversed_str += s[i]
#     # Return the fully constructed reversed string
#     return reversed_str
def move_zeros(nums):
    # Initialize a pointer to keep track of where the next non-zero element should go
    insert_pos = 0
    # Iterate through the entire array using a 'for' loop
    for i in range(len(nums)):
        # Check if the current element is not a zero
        if nums[i] != 0:
            # Swap the current non-zero element with the element at the insert_pos
            # This effectively pushes non-zeros to the front
            nums[insert_pos], nums[i] = nums[i], nums[insert_pos]
            # Increment the insert position for the next non-zero element
            insert_pos += 1
    # The function modifies the list in place, so returning is optional but good practice
    return nums
m= list(input("Enter a string: "))
print(move_zeros(m))