# Project 03: The Run-Length Encoder (Compression)
# Scenario: You are building a file compression tool. To save space, sequences of repeated characters should be stored as the count followed by the character.

# Functional Requirements:

# Input a string: "AAAABBBCCDAA".
# Iterate through the string.
# Detect when a character changes from the previous one.
# Output the compressed version: "4A3B2C1D2A".
# Stub Code:

# Python

# 

# raw = "AAAABBBCCDAA"

# compressed = ""

# # Hint: You need to track the 'current' character and a 'counter'

# # Initialize them before starting the loop.


# for i in range(len(raw)):

#     # Student Logic:

#     # Check if this char is same as previous.

#     # If yes, increment count.

#     # If no, append to string and reset count.

#     pass

# The Hardest Part (Hint):

# The "Edge Case" at the end of the string. The loop finishes when it hits the last letter, but the code usually prints the count after a switch occurs.

# Test Case: Input "AABB".
# Loop i=1: 'A' == 'A', count becomes 2.
# Loop i=2: 'B' != 'A', add "2A" to result, reset count to 1.
# Loop i=3: 'B' == 'B', count becomes 2.
# Loop Ends. The final "2B" is still in the memory but hasn't been added to the result string yet. You need one final append after the loop.


# raw = input()
# compressed = ""
# counter = 1
# for i in range(1,len(raw)):
#     if raw[i] == raw[i-1]:
#         counter += 1
#     else:
#         compressed += str(counter) + raw[i-1]
#         counter = 1
# compressed += str(counter) + raw[-1]
# print(compressed)






