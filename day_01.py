print("Adınızı giriniz: ")
ad = input()

print("Yaşınızı giriniz: ")
yas = int(input())

print("Aylık gelirinizi giriniz: ")
gelir = float(input())

print(f"Merhaba {ad}, 10 yıl sonra {yas + 10} yaşında olacaksınız ve yıllık geliriniz tahmini olarak {gelir * 12:,.0f} TL olacaktır.")