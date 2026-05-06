# --- Shaxs ---
class Shaxs:
    def __init__(self, ism, familiya, passport, tyil, manzil):
        self.ism = ism
        self.familiya = familiya
        self.passport = passport
        self.tyil = tyil
        self.manzil = manzil

    def get_info(self):
        return f"{self.ism} {self.familiya}. Passport: {self.passport}, Tug'ilgan yili: {self.tyil}"


# --- Talaba (Shaxs dan meros) ---
class Talaba(Shaxs):
    """Talaba klassi"""

    def __init__(self, ism, familiya, passport, tyil, idraqam, manzil):
        # MUHIM: manzilni ham super() ga uzatamiz
        super().__init__(ism, familiya, passport, tyil, manzil)
        self.idraqam = idraqam
        self.bosqich = 1  # default 1

    def get_id(self):
        return self.idraqam

    def get_bosqich(self):
        return self.bosqich

    def get_info(self):
        info = f"{self.ism} {self.familiya}. "
        info += f"{self.get_bosqich()}-bosqich. ID raqami: {self.idraqam}. "
        info += f"Manzil: {self.manzil.get_manzil()}"
        return info


class Manzil:
    """Manzil saqlash uchun klass"""

    def __init__(self, uy, kocha, tuman, viloyat):
        self.uy = uy
        self.kocha = kocha
        self.tuman = tuman
        self.viloyat = viloyat

    def get_manzil(self):
        manzil = f"{self.viloyat} viloyati, {self.tuman} tumani, "
        manzil += f"{self.kocha} ko'chasi, {self.uy}-uy"
        return manzil


talaba = Manzil(75, "Donur", "Chust", "Namangan")