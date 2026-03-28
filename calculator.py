num1 = float(input("ادخل الرقم الأول: "))
num2 = float(input("ادخل الرقم الثاني: "))
operation = input("اختار العملية (+ - * /): ")

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "خطأ: القسمة على 0"
else:
    result = "عملية غير معروفة"

print("النتيجة:", result)
