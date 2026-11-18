students = {'BW': 421, 'HM': 157, 'IG': 282, 'RM': 129, 'EI': 396, 'EM': 174,
            'MT': 197, 'FF': 192, 'IF': 349, 'KI': 168,'UX': 304, 'EE': 191,
            'FT': 115, 'LT': 323, 'MB': 282,'EG': 148, 'WI': 435}

course_name = input("Course course_name: ")

if course_name in students:
    print("Number of students:", students[course_name])
else:
    print("Unknown course course_name:", course_name)