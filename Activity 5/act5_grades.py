#DANIEL IVAN CASTILLO
#BAET 2102
#GRADE LIST ANALYZER

quiz_scores = []

for quiz_no in range(1, 6):
    entered_score = float(input(f"Enter quiz score {quiz_no}: "))
    quiz_scores.append(entered_score)

ordered_scores = sorted(quiz_scores)
top_score = max(quiz_scores)
bottom_score = min(quiz_scores)
mean_score = sum(quiz_scores) / len(quiz_scores)

print("Sorted scores:", ordered_scores)
print("Highest score:", top_score)
print("Lowest score:", bottom_score)
print("Average score:", format(round(mean_score, 1), ".1f"))
