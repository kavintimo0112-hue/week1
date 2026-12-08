name = "S.B. Kavin Timo"
maths = 85
python = 90
english = 75
total = maths + python + english
average = total / 3
passed = average >= 50
result = (maths >= 35) and (python >= 35) and (english >= 35)
print("STUDENT MARK DETAILS")
print("----------------------")
print("Name:", name)
print("Maths:", maths)
print("Python:", python)
print("English:", english)
print("Total Marks:", total)
print("Average:", average)
if passed and result:
    print("Result: PASS")
else:
    print("Result: FAIL")
