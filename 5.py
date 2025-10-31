# Bu dastur foydalanuvchining ismi va familiyasini tartib bilan chiqaradi

# Name (ism) nomli class yaratamiz
class Name:
    # __init__ bu boshlang‘ich funksiya — foydalanuvchi yaratilganda ishga tushadi
    def __init__(self, fname, lname):
        # Har bir ismning birinchi harfini katta, qolganlarini kichik qilamiz
        self.fname = fname.capitalize()  # masalan, "john" -> "John"
        self.lname = lname.capitalize()  # masalan, "SMITH" -> "Smith"

        # To‘liq ism — ism va familiyani orasiga bo‘sh joy bilan yozamiz
        self.fullname = f"{self.fname} {self.lname}"

        # Bosh harflar — ismning 1-harfi + "." + familiyaning 1-harfi + "."
        self.initials = f"{self.fname[0]}.{self.lname[0]}."


# Endi bir nechta foydalanuvchi yaratamiz
a1 = Name("john", "SMITH")
a2 = Name("mary", "sUE")
a3 = Name("ANtOnY", "walKer")

# Natijalarni chiqaramiz
print(a1.fname)      # John
print(a1.lname)      # Smith
print(a1.fullname)   # John Smith
print(a1.initials)   # J.S

print(a2.fullname)   # Mary Sue
print(a3.initials)   # A.W
