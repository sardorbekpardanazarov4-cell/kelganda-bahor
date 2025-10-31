# Bu dastur futbolchi haqidagi ma'lumotlarni saqlaydi va chiqaradi

# Player (futbolchi) degan class yaratamiz
class Player:
    # __init__ bu boshlang'ich qism, futbolchining ma'lumotlarini saqlaydi
    def __init__(self, ism, yosh, boy, vazn):
        self.ism = ism     # Futbolchining ismini saqlaydi
        self.yosh = yosh   # Futbolchining yoshini saqlaydi
        self.boy = boy     # Futbolchining bo‘yini (sm da) saqlaydi
        self.vazn = vazn   # Futbolchining vaznini (kg da) saqlaydi

    # Futbolchining yoshini chiqaruvchi metod
    def get_age(self):
        return f"{self.ism} {self.yosh} yoshda"

    # Futbolchining bo‘yini chiqaruvchi metod
    def get_height(self):
        return f"{self.ism} bo‘yi {self.boy} sm"

    # Futbolchining vaznini chiqaruvchi metod
    def get_weight(self):
        return f"{self.ism} vazni {self.vazn} kg"


# Endi futbolchi obyektini yaratamiz
p1 = Player("David Jones", 16, 185, 70)

# Har bir metodni chaqirib natijani ekranga chiqaramiz
print(p1.get_age())     # David Jones 25 yoshda
print(p1.get_height())  # David Jones bo‘yi 175 sm
print(p1.get_weight())  # David Jones vazni 75 kg
