a = "programming"

freq={}

# Count character frequency
for char in a:
    if char in freq: #If character exists in frequency dictionary
        freq[char] +=1 # increment the count one of the character
    else:
        freq[char] = 1 # else assign 1 count for that character

# Find the first unique character
for char in a:
    if freq[char] == 1:
        print(char)
        break

