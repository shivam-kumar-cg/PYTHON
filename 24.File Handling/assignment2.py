
import csv
import json

# 1

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    next(reader)

    for row in reader:
        print(row[0] + ": " + row[1])


# 2

products = [["Pen", 10], ["Notebook", 50], ["Pencil", 5]]

with open("products.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "price"])
    writer.writerows(products)


# 3

employee = [103, "Amit"]

with open("employees.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(employee)


# 4

with open("student.json", "r") as file:
    data = json.load(file)

print("Name:", data["name"])
print("Age:", data["age"])
print("Course:", data["course"])


# 5

profile = {
    "name": "Ravi",
    "skills": ["Python", "Git"],
    "active": True
}

with open("profile.json", "w") as file:
    json.dump(profile, file, indent=4)


# 6

total = 0
count = 0

with open("marks.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total += int(row["marks"])
        count += 1

if count == 0:
    print("No records found")
else:
    average = total / count
    print("Total:", total)
    print("Average:", format(average, ".2f"))


# 7

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    with open("passed.csv", "w", newline="") as new_file:
        writer = csv.writer(new_file)

        writer.writerow(["name", "marks"])

        for row in reader:
            if int(row["marks"]) >= 40:
                writer.writerow([row["name"], row["marks"]])


# 8

search = input("Enter product name: ")

found = False

with open("productss.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["name"].lower() == search.lower():
            print(row["name"] + ": " + row["price"])
            found = True
            break

if found == False:
    print("Product not found")


# 9

with open("students.json", "r") as file:
    students = json.load(file)

if len(students) == 0:
    print("No students found")
else:
    highest = students[0]["marks"]

    for student in students:
        if student["marks"] > highest:
            highest = student["marks"]

    for student in students:
        if student["marks"] == highest:
            print(student["name"] + ":",
                  student["marks"])


# 10

with open("inventory.json", "r") as file:
    inventory = json.load(file)

product_id = int(input("Enter product ID: "))
new_quantity = int(input("Enter new quantity: "))

found = False

for product in inventory:
    if product["id"] == product_id:
        product["quantity"] = new_quantity
        found = True
        break

if found:
    with open("inventory.json", "w") as file:
        json.dump(inventory, file, indent=4)
else:
    print("Product not found")



# 11

students = []

with open("studen.csv", "r") as file:
    data = csv.DictReader(file)

    for row in data:
        student = {
            "name": row["name"],
            "marks": int(row["marks"])
        }

        students.append(student)

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("Data converted successfully")



#12


with open("employees.json", "r") as file:
    employees = json.load(file)

with open("employees.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["id", "name", "department"]
    )

    writer.writeheader()

    for employee in employees:
        writer.writerow(employee)

print("JSON converted to CSV")


#13


summary = {}

with open("employee.csv", "r") as file:
    data = csv.DictReader(file)

    for row in data:
        department = row["department"]
        salary = int(row["salary"])

        if department not in summary:
            summary[department] = {
                "count": 0,
                "total_salary": 0
            }

        summary[department]["count"] += 1
        summary[department]["total_salary"] += salary

with open("summary.json", "w") as file:
    json.dump(summary, file, indent=4)

print("Salary summary created")


#14


with open("results.json", "r") as file:
    students = json.load(file)

with open("report.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "total", "average", "result"])

    for student in students:
        name = student["name"]
        marks = student["marks"]

        total = sum(marks.values())
        average = total / len(marks)

        result = "Pass"

        for mark in marks.values():
            if mark < 40:
                result = "Fail"

        writer.writerow([
            name,
            total,
            f"{average:.2f}",
            result
        ])

print("Student report created")


#15

with open("products.json", "r") as file:
    products = json.load(file)

sales_report = {}
total_revenue = 0

with open("sales.csv", "r") as file:
    data = csv.DictReader(file)

    for row in data:
        product_id = row["product_id"]
        quantity = int(row["quantity"])

        name = products[product_id]["name"]
        price = products[product_id]["price"]

        revenue = quantity * price

        if product_id not in sales_report:
            sales_report[product_id] = {
                "name": name,
                "quantity_sold": 0,
                "revenue": 0
            }

        sales_report[product_id]["quantity_sold"] += quantity
        sales_report[product_id]["revenue"] += revenue

        total_revenue += revenue

final_report = {
    "products": sales_report,
    "total_revenue": total_revenue
}

with open("sales_report.json", "w") as file:
    json.dump(final_report, file, indent=4)

print("Sales report created")


