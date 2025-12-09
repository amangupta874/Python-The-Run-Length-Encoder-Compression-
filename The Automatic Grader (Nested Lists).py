# Project 06: The Automatic Grader (Nested Lists)
# Scenario: You have a list of correct answers for a test. You also have a list of students, where each student is represented by a list containing their name and their answers. You need to grade them.

# Functional Requirements:

# Master Answer Key: ['A', 'B', 'A', 'C', 'D']
# Student Data (Nested List): [["John", ['A', 'B', 'B', 'C', 'D']], ["Jane", ['A', 'A', 'A', 'A', 'A']]]
# Loop through every student.
# Inside that loop, loop through their answers.
# Compare student_answer[i] vs key[i]. Calculate a score.
# Print a report card: "John: 4/5 (80%)".


ans=input().split(",")
n=int(input())

for i in range(n):
  name=input()
  s_m=input().split(",")
  
  c=0
  if len(ans)==len(s_m):
    for i in range(len(s_m)):
      if ans[i]==s_m[i]:
        c+=1
  else:
    print("Invalid marks")
    
  print(f"{name} score:{c}/{len(ans)}")