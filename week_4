#w.a.p to complete edit distance(leverstitein distance b/w 2 strings)
def edit_distance(str1, str2):
    m = len(str1)
    n = len(str2)

    # Create a matrix
    dp = [[0 for j in range(n + 1)] for i in range(m + 1)]

    # Initialize first column
    for i in range(m + 1):
        dp[i][0] = i

    # Initialize first row
    for j in range(n + 1):
        dp[0][j] = j

    # Fill the matrix
    for i in range(1, m + 1):
        for j in range(1, n + 1):

            if str1[i - 1] == str2[j - 1]:
                cost = 0
            else:
                cost = 1

            dp[i][j] = min(
                dp[i - 1][j] + 1,      # Deletion
                dp[i][j - 1] + 1,      # Insertion
                dp[i - 1][j - 1] + cost  # Substitution
            )

    return dp[m][n]


# Main program
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

distance = edit_distance(str1, str2)

print("Edit Distance:", distance)


#with using nltk
# Edit Distance using NLTK

import nltk
from nltk.metrics.distance import edit_distance

# Input two strings
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

# Calculate edit distance
distance = edit_distance(str1, str2)

# Display result
print("First String:", str1)
print("Second String:", str2)
print("Edit Distance:", distance)