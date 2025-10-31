# Bu dastur oddiy kalkulyator yasaydi

# Kalkulyator uchun class yaratamiz
class Kalkulyator:
    # Bu joyda kalkulyator ishga tushganda xabar chiqaramiz (constructor)
    def __init__(self):
        print("Kalkulyator tayyor!")  # Dastur ishga tushganini bildiradi

    # Qo‘shish funksiyasi
    def qoshish(self, a, b):
        return a + b  # a va b sonlarini qo‘shadi

    # Ayirish funksiyasi
    def ayirish(self, a, b):
        return a - b  # a dan b ni ayiradi

    # Ko‘paytirish funksiyasi
    def kopaytirish(self, a, b):
        return a * b  # a ni b ga ko‘paytiradi

    # Bo‘lish funksiyasi
    def bolish(self, a, b):
        # nolga bo‘lishdan himoya
        if b == 0:
            return "Xatolik: 0 ga bo‘lish mumkin emas!"
        return a / b  # a ni b ga bo‘ladi


# Endi kalkulyator obyektini yaratamiz
kalkulyator = Kalkulyator()

# Har bir amalni tekshiramiz
print(kalkulyator.qoshish(10, 5))      # 10 + 5 = 15
print(kalkulyator.ayirish(10, 5))      # 10 - 5 = 5
print(kalkulyator.kopaytirish)
