# Bu dastur odamlarning yoshini solishtiradi

# Odam degan class (shablon) yaratamiz
class Odam:
    # Bu joyda odam yaratilganda uning ismi va yoshi kiritiladi
    def __init__(self, ism, yosh):
        self.ism = ism   # Odamning ismini saqlaydi
        self.yosh = yosh # Odamning yoshini saqlaydi

    # Bu metod boshqa odamning yoshini solishtiradi
    def yoshni_taqqoslash(self, boshqa):
        # Agar bu odamning yoshi kichik bo‘lsa
        if self.yosh < boshqa.yosh:
            return f"{boshqa.ism} mendan katta."
        # Agar bu odamning yoshi katta bo‘lsa
        elif self.yosh > boshqa.yosh:
            return f"{boshqa.ism} mendan kichik."
        # Agar yoshlar teng bo‘lsa
        else:
            return f"{boshqa.ism} men bilan teng yoshda."


# Endi uchta odam yaratamiz
odam1 = Odam("Sardor", 24)  # Sardorning yoshi 24
odam2 = Odam("Jasur", 36)   # Jasurning yoshi 36
odam3 = Odam("Laylo", 24)   # Layloning yoshi 24

# Endi ularni solishtiramiz va natijani chiqaramiz
print(odam1.yoshni_taqqoslash(odam2))  # Jasur mendan katta.
print(odam2.yoshni_taqqoslash(odam1))  # Sardor mendan kichik.
print(odam1.yoshni_taqqoslash(odam3))  # Laylo men bilan teng yoshda.
