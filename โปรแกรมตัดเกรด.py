score = int(input("ป้อนคะแนนสอบ: "))
print("คะแนนสอบของคุณคือ:", score)
grade = None

if score >= 80 and score <= 100: #80-100
    grade = "A"
elif score >= 70 and score < 80: #70-79
    grade = "B"
elif score >= 0 and score < 70: #0-69
    grade = "F" 
else:
    print("คะแนนสอบไม่ถูกต้อง")

print("เกรดของคุณคือ:", grade)
#jack06444