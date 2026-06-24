
grades={"Alice": 85, "Bob": 92, "Charlie": 78, "David": 95, "Eve": 88}
total_score=0
for score in grades.values():
    total_score += score
average_score = total_score / len(grades)
top_score=max(grades.values())
bottom_score=min(grades.values())
top_score=[name for name, score in grades.items() if score == top_score][0]
bottom_score=[name for name, score in grades.items() if score == bottom_score][0]
print(f"class average : {average_score}")
print(f"top score : {top_score} ({top_score})")
print(f"bottom score : {bottom_score} ({bottom_score})")
search_name=input("Enter a name to search for their score: ")
result=grades.get(search_name, "Name not found.")
print(f"grade: {result}")