# Problem: Exam
# Link: https://open.kattis.com/contests/uaitfj/problems/exam

# Input
f_correct = int(input())  # The number of correct answers from friend
my_ans = input()
f_ans = input()

in_common = 0  # Questions where both answers are the same

# Go through both string and count common answers
for i in range(len(my_ans)):
    if my_ans[i] == f_ans[i]:
        in_common += 1

if in_common <= f_correct:
    # if in common is smaller than the number of correct answers from friend, all in common could be correct + all the one friend did't get right
    max_score = in_common + len(my_ans) - f_correct
else:
    # else all the correct one could be in common, plus the one I haven't in common
    max_score = f_correct + len(my_ans) - in_common



# Output
print(max_score)
