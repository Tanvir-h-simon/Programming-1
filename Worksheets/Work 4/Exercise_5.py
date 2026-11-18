salespersons_list = [ ('John', 'Miller', 46, 18.67),
                      ('Randy', 'Steiner', 48, 27.99),
                      ('Tina', 'Baker', 53, 27.23),
                      ('Andrea', 'Baker', 40, 31.75),
                      ('Eve', 'Turner', 44, 18.99),
                      ('Henry', 'James', 50, 23.56)]

# for first_name, last_name, number, unit_price in salespersons_list:
#     print(f"Name: {first_name} {last_name}, Number: {number}, Unit Price: {unit_price}")

# first_name, last_name, number, unit_price = zip(*salespersons_list) # Unzip
# print(first_name)
# print(last_name)
# print(number)
# print(unit_price)

# def revenue(salesperson):
#     return salesperson[2] * salesperson[3] # Revenue = number * unit_price
#
# def course_name(salesperson):
#     return salesperson[1], salesperson[0] # last_name, first_name
#
# sort_by_revenue = sorted(salespersons_list, key=revenue)
# print("Sorted by revenue: ")
# print(sort_by_revenue)
#
# sort_by_name = sorted(salespersons_list, key=course_name)
# print("Sorted by last course_name, then first course_name: ")
# print(sort_by_name)

sort_by_revenue = sorted(salespersons_list, key=lambda salesperson: (salesperson[2] * salesperson[3]))
print("Sorted by revenue: ")
print(sort_by_revenue)

sort_by_name = sorted(salespersons_list, key=lambda salesperson: (salesperson[1], salesperson[0]))
print("Sorted by last course_name, then first course_name: ")
print(sort_by_name)