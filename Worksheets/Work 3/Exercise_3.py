def calculate_grade(points):
    if points >= 72.0:
        return 1.0
    elif points >= 68.0:
        return 1.3
    elif points >= 64.0:
        return 1.7
    elif points >= 60.0:
        return 2.0
    elif points >= 56.0:
        return 2.3
    elif points >= 52.0:
        return 2.7
    elif points >= 48.0:
        return 3.0
    elif points >= 44.0:
        return 3.3
    elif points >= 40.0:
        return 3.7
    elif points >= 36.0:
        return 4.0
    else:
        return 5.0

with open("points.csv", "r") as rf:
    with open("grades.txt", "w") as wf:

        total_points = 0.0
        for line in rf:
            points_str = line.split(";")
            # print(points_str[0])
            matrix_num = points_str[0].strip()
            # print(points_str[1:])
            points = list(map(float, points_str[1:]))

            total_points = sum(points)
            # print(total_points)
            grade = calculate_grade(total_points)

            header = "Number A1 A2 A3 A4 A5 A6 A7 A8 Points Grade"
            wf.write(header + "\n")
            wf.write(f"{matrix_num}")

            # Write each score one by one from the list
            for p in points:
                wf.write(f"{p} ")

            wf.write(f"{total_points} {grade}\n")

    print("File written successfully!")