# Bu dastur ishchi (xodim) haqidagi ma'lumotlarni saqlaydi

# Employee (xodim) nomli class yaratamiz
class Employee:
    # __init__ bu boshlang'ich qism, xodim yaratilganda avtomatik ishlaydi
    def __init__(self, firstname, lastname):
        self.firstname = firstname  # Xodimning ismini saqlaydi
        self.lastname = lastname    # Xodimning familiyasini saqlaydi

        # To‘liq ism (fullname) — ism va familiya orasiga bo‘sh joy qo‘shiladi
        self.fullname = f"{firstname} {lastname}"

        # Email — ism va familiya kichik harflarda, orasiga nuqta qo‘yiladi
        # va oxiriga @company.com qo‘shiladi
        self.email = f"{firstname.lower()}.{lastname.lower()}@company.com"


# Endi 3 ta xodim yaratamiz
emp_1 = Employee("John", "Smith")
emp_2 = Employee("Mary", "Sue")
emp_3 = Employee("Antony", "Walker")

# Natijalarni ekranga chiqaramiz
print(emp_1.fullname)   # John Smith
print(emp_2.email)      # mary.sue@company.com
print(emp_3.firstname)  # Antony
