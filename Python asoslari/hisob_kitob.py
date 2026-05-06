# hisob_kitob.py

def qoshish(a, b):
    """Ikki sonni qo'shadi."""
    return a + b

def ayirish(a, b):
    """Ikki sonni ayiradi."""
    return a - b

def kopaytirish(a, b):
    """Ikki sonni ko'paytiradi."""
    return a * b

def bolish(a, b):
    """Ikki sonni bo'ladi. Nolga bo'lish xatosini tekshiradi."""
    if b == 0:
        raise ValueError("Nolga bo'lish mumkin emas!")
    return a / b

PI = 3.14159 # Modul ichidagi o'zgaruvchi