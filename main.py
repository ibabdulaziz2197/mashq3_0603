# 10
def solishtir(matn, matn1):
    if len(matn) == len(matn1):
        return "Uzunligi teng"
    else:
        return "Uzunligi teng emas"

res = solishtir('salom', 'salom')
print(res)


# 12
def tekshir(email):
    if "@" in email and "." in email:
        return "Email togri"
    else:
        return "Email notogri"

res = tekshir('@jhwheh')
print(res)


# 13
def uzun(matn):
    if len(matn) < 3:
        return "juda qisqa"
    elif 3 < len(matn) <= 10:
        return "normal"
    else:
        return "juda uzun"

res = uzun('na gap dunyo')
print(res)

# 14
def tekshir(son):
    if son > 100 and son % 2 == 0:
        return "kata juft"
    else:
        return "Shartga mos emas"

res = tekshir(112)
print(res)

# 16
def juft(a, b):
    if a % 2 == 0 and b % 2 == 0:
        return "Ikkalasi juft"
    elif a % 2 != 0 and b % 2 != 0:
        return "Ikkalasi toq"
    else:
        return "Aralash"

res = juft(1,5)
print(res)

# 20
def tekshir(login, parol):
    if len(login) >= 6 and len(parol) >= 6:
        return "Qabul qilindi"
    else:
        return "Malumotlar juda qisqa"

res = tekshir(222)
print(res)
