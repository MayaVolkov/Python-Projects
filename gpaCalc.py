#this program takes your class grades and calculates it
def main():

    #asks for each classes grades, the amount of times the prompt runs conditionally based on amt of classes
    amt = int(input("how many classes did you take this semester? "))
    finalGpa = gpaCalc(amt)
    finalGpa = round(finalGpa, 2)
    print(f"Your GPA is: {finalGpa}")

def gpaCalc(a):
        #asks for each classes grades, the amount of times the prompt runs conditionally based on amt of classes
    finalPoints = 0

    for i in range(a):
        grade = float(input("what grade did you get? "))
        #use pointCalc to convert numerical grades to points
        grade = pointCalc(grade)
        #then I need to add all those points up -> finalPoints
        finalPoints += grade

    finalGrade = finalPoints/a
    return finalGrade

#separate function for determining the points:
def pointCalc(grade):
    if grade >= 90:
        return 4.0
    elif grade >=80:
        return 3.0
    elif grade >=70:
        return 2.0
    elif grade>=60:
        return 1.0
    else:
        return 0.0

"""
A = grade =>90 = 4.0
B = 80=<grade<89 = 3.0
C = 70=<grade<79 = 2.0
D = 60=<grade<69 = 1.0
F = grade>50 = 0.0
"""

main()
