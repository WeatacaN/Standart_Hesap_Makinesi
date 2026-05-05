def topla(x, y):
    return x + y

def cikar(x, y):
    return x - y

def carp(x, y):
    return x * y

def bol(x, y):
    if y == 0:
        return "Hata: Bir sayı sıfıra bölünemez!"
    return x / y

print("--- Temel Hesap Makinesi ---")
print("Yapabileceğiniz İşlemler:")
print("1. Toplama (+)")
print("2. Çıkarma (-)")
print("3. Çarpma (*)")
print("4. Bölme (/)")

while True:
    islem = input("\nYapmak istediğiniz işlemi girin (+, -, *, /) veya çıkmak için 'q' tuşuna basın: ")
    
    if islem.lower() == 'q':
        print("Çıkış yapılıyor. İyi günler!")
        break
        
    if islem in ('+', '-', '*', '/'):
        try:
            sayi1 = float(input("Birinci sayıyı girin: "))
            sayi2 = float(input("İkinci sayıyı girin: "))

            if islem == '+':
                print("Sonuç:", topla(sayi1, sayi2))
            elif islem == '-':
                print("Sonuç:", cikar(sayi1, sayi2))
            elif islem == '*':
                print("Sonuç:", carp(sayi1, sayi2))
            elif islem == '/':
                print("Sonuç:", bol(sayi1, sayi2))
        except ValueError:
            print("Lütfen sadece rakam giriniz!")
    else:
        print("Geçersiz bir işlem girdiniz. Lütfen tekrar deneyin.")