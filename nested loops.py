# Ask the user to enter a word (string input)
string = input ("please enter a word:")

# Ask the user to enter a single character to search for
char = input ("please enter your character")

# initialize a counter variable i to track the index in the string
i = 0
# initialize count to keep track of how many times the character appears
count = 0 

# loop through each character in the string using its index 
while i < len(string): #continue looping as long as i is less than the length of the string
    if string[i] == char:  # check if the current character matches the target character
        count = count + 1  # if it matches, increase the count by 1 
        i = i + 1 # move to the next character by icreasing the index

        # ater the loop finishes, print the total number of occurrences found
        print('the total number of times ', char, "has occrred =", count)
        