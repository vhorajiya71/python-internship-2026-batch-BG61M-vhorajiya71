employees = {
    "Ayman": 10000,
    "Saniya": 20000,
    "Zoya": 30000,
    "Jiya": 40000,
    "Aasiya": 50000
}

sorted_employees = sorted(employees.items(), key=lambda x: x[1], reverse=True)

print("Top 3 highest paid employees:")

for name, salary in sorted_employees[:3]:
    print(name, ":", salary)