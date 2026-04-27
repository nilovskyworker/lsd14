
import csv
import json

# Задание 1
print("1. Конвертируем книги...")
with open('books.csv', 'r', encoding='utf-8') as f:
    books = list(csv.DictReader(f))

for b in books:
    price = float(b['Цена'])
    b['Скидка'] = price * 0.1
    b['Цена_со_скидкой'] = price - b['Скидка']
    year = int(b['Год'])
    if year <= 1900:
        b['Век'] = 19
    elif year <= 2000:
        b['Век'] = 20
    else:
        b['Век'] = 21

with open('books_discount.json', 'w', encoding='utf-8') as f:
    json.dump(books, f, ensure_ascii=False, indent=4)
print("   ✅ books_discount.json")

# Задание 2
print("2. Обрабатываем сотрудников...")
with open('employees.json', 'r', encoding='utf-8') as f:
    emps = json.load(f)

for e in emps:
    salary = e['hours'] * e['rate']
    if e['department'] == 'Sales':
        bonus = salary * 0.05
    else:
        bonus = salary * 0.1
    e['total_salary'] = salary + bonus

filtered = []
for e in emps:
    if e['total_salary'] > 30000:
        filtered.append(e)

filtered.sort(key=lambda x: x['total_salary'], reverse=True)

if filtered:
    with open('employees_filtered.csv', 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=filtered[0].keys())
        writer.writeheader()
        writer.writerows(filtered)
print("   ✅ employees_filtered.csv")

# Задание 3
print("3. Анализируем продажи...")
with open('sales.csv', 'r', encoding='utf-8') as f:
    sales = list(csv.DictReader(f))

products = {}
days = {}

for s in sales:
    product = s['Товар']
    qty = int(s['Количество'])
    price = int(s['Цена'])
    revenue = qty * price
    
    if product not in products:
        products[product] = [0, 0]
    products[product][0] += qty
    products[product][1] += revenue
    
    day = s['Дата']
    if day not in days:
        days[day] = 0
    days[day] += revenue

best_product = None
best_product_rev = 0
for p, data in products.items():
    if data[1] > best_product_rev:
        best_product_rev = data[1]
        best_product = p

best_day = None
best_day_rev = 0
for d, rev in days.items():
    if rev > best_day_rev:
        best_day_rev = rev
        best_day = d

total_rev = 0
total_items = 0
for p, data in products.items():
    total_rev += data[1]
    total_items += data[0]

summary = {
    'total_revenue': total_rev,
    'total_items_sold': total_items,
    'best_product': best_product,
    'best_product_revenue': best_product_rev,
    'best_day': best_day,
    'best_day_revenue': best_day_rev
}

with open('sales_summary.json', 'w', encoding='utf-8') as f:
    json.dump(summary, f, ensure_ascii=False, indent=4)

with open('sales_by_product.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Товар', 'Количество', 'Выручка'])
    for p, data in products.items():
        writer.writerow([p, data[0], data[1]])
print("   ✅ sales_summary.json и sales_by_product.csv")

# Задание 4
print("4. Объединяем студентов и оценки...")
with open('students.csv', 'r', encoding='utf-8') as f:
    students = list(csv.DictReader(f))

with open('grades.json', 'r', encoding='utf-8') as f:
    grades = json.load(f)

result = []
for s in students:
    sid = int(s['student_id'])
    student_grades = []
    for g in grades:
        if g['student_id'] == sid:
            student_grades.append({'subject': g['subject'], 'grade': g['grade']})
    
    if student_grades:
        total = 0
        for g in student_grades:
            total += g['grade']
        avg = total / len(student_grades)
        
        if avg >= 4.5:
            status = 'отличник'
        elif avg >= 3.5:
            status = 'хорошист'
        else:
            status = 'троечник'
        
        result.append({
            'student_id': sid,
            'name': s['name'],
            'group': s['group'],
            'grades': student_grades,
            'average': avg,
            'status': status
        })

with open('students_full_report.json', 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=4)
print("   ✅ students_full_report.json")

# Задание 5
print("5. Очищаем грязные данные...")
with open('dirty_data.csv', 'r', encoding='utf-8') as f:
    dirty = list(csv.DictReader(f))

clean = []
for row in dirty:
    name = row['Имя'].strip().title()
    
    phone_raw = row['Телефон']
    digits = ''
    for c in phone_raw:
        if c.isdigit():
            digits += c
    
    if len(digits) == 11:
        phone = f"+7-{digits[1:4]}-{digits[4:7]}-{digits[7:9]}-{digits[9:11]}"
    elif len(digits) == 10:
        phone = f"+7-{digits[0:3]}-{digits[3:6]}-{digits[6:8]}-{digits[8:10]}"
    else:
        phone = None
    
    email = row['Email']
    if '@' in email and '.' in email.split('@')[1] and ' ' not in email:
        valid_email = email
    else:
        valid_email = None
    
    age_str = row['Возраст']
    age_digits = ''
    for c in age_str:
        if c.isdigit():
            age_digits += c
    
    if age_digits:
        age = int(age_digits)
    else:
        age = None
    
    valid = (name and phone and valid_email and age)
    
    clean.append({
        'Имя': name,
        'Телефон': phone if phone else row['Телефон'],
        'Email': valid_email if valid_email else row['Email'],
        'Возраст': age if age else row['Возраст'],
        'Валидный': valid
    })

with open('clean_data.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['Имя', 'Телефон', 'Email', 'Возраст', 'Валидный'])
    writer.writeheader()
    writer.writerows(clean)

with open('clean_data.json', 'w', encoding='utf-8') as f:
    json.dump(clean, f, ensure_ascii=False, indent=4)
print("   ✅ clean_data.csv и clean_data.json")

# Задание 6
print("6. Генерируем отчет...")
with open('sales.csv', 'r', encoding='utf-8') as f:
    sales = list(csv.DictReader(f))

products_total = {}
for s in sales:
    p = s['Товар']
    rev = int(s['Количество']) * int(s['Цена'])
    if p not in products_total:
        products_total[p] = 0
    products_total[p] += rev

sorted_products = []
for p in products_total:
    sorted_products.append((p, products_total[p]))
sorted_products.sort(key=lambda x: x[1], reverse=True)

from datetime import datetime
report = "========================================\n"
report += "ОТЧЕТ ПО ДАННЫМ\n"
report += "========================================\n"
report += f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
report += f"Количество записей: {len(sales)}\n\n"
report += "ТОП-5 ПО ВЫРУЧКЕ:\n"

for i in range(min(5, len(sorted_products))):
    report += f"{i+1}. {sorted_products[i][0]} - {sorted_products[i][1]} руб.\n"

report += "\n========================================\n"

with open('report.txt', 'w', encoding='utf-8') as f:
    f.write(report)
print("   ✅ report.txt")

print("\n" + "="*30)
print("ВСЕ ЗАДАНИЯ ВЫПОЛНЕНЫ!")