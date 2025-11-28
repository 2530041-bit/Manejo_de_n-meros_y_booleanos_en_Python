
# PORTADA

# Nombre: Luis Garcia
# Matrícula: 2530041
# Grupo: 1-3

# RESUMEN EJECUTIVO

"""
En Python, los tipos numéricos int y float permiten representar
cantidades enteras y valores decimales respectivamente. Los
booleanos (True y False) se obtienen mediante comparaciones
lógicas y permiten tomar decisiones dentro de un programa.
Validar rangos evita errores como divisiones entre cero o valores
imposibles. Este documento contiene seis problemas que utilizan
aritmética, conversiones, booleanos, condiciones y validaciones,
junto con casos de prueba para cada solución.
"""


# PRINCIPIOS Y BUENAS PRÁCTICAS

# - Usar int para cantidades enteras y float para decimales.
# - Evitar repetir cálculos innecesarios guardando valores.
# - Validar siempre datos antes de operar (>= 0, evitar dividir entre 0).
# - Usar nombres descriptivos de variables.
# - Explicar qué significa cada booleano dentro del contexto.


# PROBLEM 1: Temperature converter and range flag

"""
Descripción:
Convierte una temperatura en Celsius a Fahrenheit y Kelvin. También determina
si la temperatura es alta (>= 30°C).

Entradas:
- temp_c (float)

Salidas:
- Fahrenheit
- Kelvin
- High temperature: true/false

Validaciones:
- La temperatura debe ser convertible a float.
- La temperatura en Kelvin no debe ser negativa.

Casos de prueba:
1) Normal: temp_c = 30 -> F = 86, K = 303.15, True
2) Borde: temp_c = -273.15 -> K = 0
3) Error: temp_c = -300 -> Kelvin negativo -> Error
"""

temp_c_input = input("Enter temperature in Celsius: ").strip()

try:
    temp_c = float(temp_c_input)
    temp_k = temp_c + 273.15

    if temp_k < 0:
        print("Error: invalid input")
    else:
        temp_f = temp_c * 9 / 5 + 32
        is_high_temperature = temp_c >= 30.0

        print("Fahrenheit:", temp_f)
        print("Kelvin:", temp_k)
        print("High temperature:", str(is_high_temperature).lower())

except ValueError:
    print("Error: invalid input")



# PROBLEM 2: Work hours and overtime payment

"""
Descripción:
Calcula el pago semanal con horas extra al 150%.

Entradas:
- hours_worked (float)
- hourly_rate (float)

Salidas:
- Regular pay
- Overtime pay
- Total pay
- Has overtime: true/false

Validaciones:
- hours_worked >= 0
- hourly_rate > 0

Casos de prueba:
1) Normal: hours=45, rate=100
2) Borde: hours=40, rate=80
3) Error: hours=-5, rate=100
"""

hours_input = input("Enter hours worked: ").strip()
rate_input = input("Enter hourly rate: ").strip()

try:
    hours_worked = float(hours_input)
    hourly_rate = float(rate_input)

    if hours_worked < 0 or hourly_rate <= 0:
        print("Error: invalid input")
    else:
        regular_hours = min(hours_worked, 40)
        overtime_hours = max(hours_worked - 40, 0)

        regular_pay = regular_hours * hourly_rate
        overtime_pay = overtime_hours * hourly_rate * 1.5
        total_pay = regular_pay + overtime_pay
        has_overtime = hours_worked > 40

        print("Regular pay:", regular_pay)
        print("Overtime pay:", overtime_pay)
        print("Total pay:", total_pay)
        print("Has overtime:", str(has_overtime).lower())

except ValueError:
    print("Error: invalid input")


# PROBLEM 3: Discount eligibility with booleans

"""
Descripción:
Determina si un cliente tiene descuento según si es estudiante,
adulto mayor o si compra más de 1000.

Entradas:
- purchase_total (float)
- is_student_text ("YES"/"NO")
- is_senior_text ("YES"/"NO")

Salidas:
- Discount eligible: true/false
- Final total

Validaciones:
- purchase_total >= 0
- textos válidos YES/NO

Casos de prueba:
1) Normal: total=1200, NO, NO → Descuento
2) Borde: total=1000, NO, NO → Descuento
3) Error: texto inválido
"""

purchase_input = input("Enter purchase total: ").strip()
student_input = input("Are you a student (YES/NO): ").strip().upper()
senior_input = input("Are you a senior (YES/NO): ").strip().upper()

try:
    purchase_total = float(purchase_input)
    if purchase_total < 0:
        print("Error: invalid input")
    elif student_input not in ("YES", "NO") or senior_input not in ("YES", "NO"):
        print("Error: invalid input")
    else:
        is_student = (student_input == "YES")
        is_senior = (senior_input == "YES")

        discount_eligible = (is_student or is_senior or purchase_total >= 1000)
        final_total = purchase_total * (0.9 if discount_eligible else 1.0)

        print("Discount eligible:", str(discount_eligible).lower())
        print("Final total:", final_total)

except ValueError:
    print("Error: invalid input")


# PROBLEM 4: Basic statistics of three integers

"""
Descripción:
Calcula suma, promedio, máximo, mínimo y si todos son pares.

Entradas:
- n1, n2, n3 (int)

Salidas:
- Sum
- Average
- Max
- Min
- All even: true/false

Casos de prueba:
1) Normal: 2,4,6
2) Borde: 0,1,2
3) Error: texto no convertible
"""

n1_input = input("Enter integer 1: ").strip()
n2_input = input("Enter integer 2: ").strip()
n3_input = input("Enter integer 3: ").strip()

try:
    n1 = int(n1_input)
    n2 = int(n2_input)
    n3 = int(n3_input)

    total_sum = n1 + n2 + n3
    average = total_sum / 3
    max_val = max(n1, n2, n3)
    min_val = min(n1, n2, n3)
    all_even = (n1 % 2 == 0 and n2 % 2 == 0 and n3 % 2 == 0)

    print("Sum:", total_sum)
    print("Average:", average)
    print("Max:", max_val)
    print("Min:", min_val)
    print("All even:", str(all_even).lower())

except ValueError:
    print("Error: invalid input")


# PROBLEM 5: Loan eligibility (income and debt ratio)

"""
Descripción:
Evalúa elegibilidad para un préstamo según ingresos, deudas y crédito.

Entradas:
- monthly_income (float)
- monthly_debt (float)
- credit_score (int)

Salidas:
- Debt ratio
- Eligible: true/false

Validaciones:
- monthly_income > 0
- monthly_debt >= 0
- credit_score >= 0

Casos de prueba:
1) Normal: income=9000, debt=2000, score=700 → True
2) Borde: income=8000, debt=3200, score=650
3) Error: income=0
"""

income_input = input("Enter monthly income: ").strip()
debt_input = input("Enter monthly debt: ").strip()
score_input = input("Enter credit score: ").strip()

try:
    monthly_income = float(income_input)
    monthly_debt = float(debt_input)
    credit_score = int(score_input)

    if monthly_income <= 0 or monthly_debt < 0 or credit_score < 0:
        print("Error: invalid input")
    else:
        debt_ratio = monthly_debt / monthly_income
        eligible = (monthly_income >= 8000 and debt_ratio <= 0.4 and credit_score >= 650)

        print("Debt ratio:", debt_ratio)
        print("Eligible:", str(eligible).lower())

except ValueError:
    print("Error: invalid input")



# PROBLEM 6: Body Mass Index (BMI)

"""
Descripción:
Calcula el BMI y clasifica el estado del usuario.

Entradas:
- weight_kg (float)
- height_m (float)

Salidas:
- BMI
- Underweight
- Normal
- Overweight

Validaciones:
- Valores mayores a 0

Casos de prueba:
1) Normal: 70 kg, 1.75 m
2) Borde: 50 kg, 1.60 m
3) Error: height = 0
"""

weight_input = input("Enter weight (kg): ").strip()
height_input = input("Enter height (m): ").strip()

try:
    weight_kg = float(weight_input)
    height_m = float(height_input)

    if weight_kg <= 0 or height_m <= 0:
        print("Error: invalid input")
    else:
        bmi = weight_kg / (height_m ** 2)
        bmi_rounded = round(bmi, 2)

        is_underweight = bmi < 18.5
        is_normal = 18.5 <= bmi < 25.0
        is_overweight = bmi >= 25.0

        print("BMI:", bmi_rounded)
        print("Underweight:", str(is_underweight).lower())
        print("Normal:", str(is_normal).lower())
        print("Overweight:", str(is_overweight).lower())

except ValueError:
    print("Error: invalid input")



# CONCLUSIONES

# Los tipos numéricos permiten manipular datos reales en cálculos
# como pagos, temperaturas o promedios. Las comparaciones generan
# booleanos que permiten tomar decisiones y clasifican datos en
# categorías. Validar rangos evita errores como divisiones entre 0.
# El uso de and, or y not facilita reglas lógicas complejas.
# Todos estos patrones se usan en sistemas de nómina, préstamos,
# descuentos, cálculos médicos y más.


# REFERENCIAS

# 1) Python Documentation - Numeric Types
# 2) Python Documentation - Boolean Type
# 3) W3Schools Python Numbers
# 4) Real Python - Booleans and Conditionals
# 5) Apuntes de clase sobre validación numérica
