import matplotlib.pyplot as plt

students = {'BW': 421, 'HM': 157, 'IG': 282, 'RM': 129, 'EI': 396, 'EM': 174,
            'MT': 197, 'FF': 192, 'IF': 349, 'KI': 168,'UX': 304, 'EE': 191,
            'FT': 115, 'LT': 323, 'MB': 282,'EG': 148, 'WI': 435}

programmes = list(students.keys())
print(programmes)

number = list(students.values())
print(number)

mean = sum(number) / len(number)
print(mean)

plt.figure(figsize=(10, 6))
plt.bar(programmes, number)
plt.title("Number of students")
plt.xlabel("Programmes")
plt.ylabel("Number of students")
plt.axhline(mean, color='red', linestyle='--', label=f"Mean = {mean:.1f}")
plt.legend()
plt.show()