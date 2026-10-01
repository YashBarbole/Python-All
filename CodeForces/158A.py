# next round

n, k = int(input().split())

scores = list(
    map(int, input().split())
)  # explain this line: input().split() reads a line of input and splits it into a list of strings, map(int, ...) converts each string to an integer, and list(...) converts the map object to a list of integers.
# here it does it takes string input , splits thoses then map convert the string splits to int and the list then convert map obj to list of int  yes?

# now we have n, k and scores list, we can proceed to solve the problem
# the problem asks for the number of participants who advance to the next round
# a participant advances if their score is at least as high as the k-th place score and greater than 0
count = 0
for score in scores:
    if (
        score >= scores[k - 1] and score > 0
    ):  # explain: a participant advances if their score is at least as high as the k-th place score (scores[k-1]) and greater than 0
        # if the condition is met, increment the count of participants advancing to the next round
        # explain with example: if scores = [5, 4, 3, 2, 1] and k = 3, then scores[k-1] = 3. A participant with score 4 will advance because 4 >= 3 and 4 > 0. A participant with score 2 will not advance because 2 < 3.

        count += 1
print(count)
