eksik_alan_sayisi = (input("Eksik alan sayısını giriniz: ").strip())
gunluk_calisma_suresi = (input("Günlük çalışma süresini giriniz (saat): ").strip().replace(',', '.'))
supheli_durum = input("Şüpheli durum var mı? (Evet/Hayır): ").strip().lower()

try:
    eksik_alan_sayisi = int(eksik_alan_sayisi)
    gunluk_calisma_suresi = float(gunluk_calisma_suresi)
except ValueError:
    print("Lütfen geçerli bir sayı giriniz.")
    exit()

if supheli_durum in ("evet", "e"):
    supheli_durum = True
elif supheli_durum in ("hayır", "h", "hayir"):
    supheli_durum = False
else:
    print("Lütfen 'Evet' veya 'Hayır' şeklinde bir cevap veriniz.")
    exit()

if eksik_alan_sayisi < 0 or gunluk_calisma_suresi < 0:
    print("Eksik alan sayısı negatif olamaz ve günlük çalışma süresi sıfırdan büyük olmalıdır.")
elif eksik_alan_sayisi == 0 and not supheli_durum:
    print("CLEAN")
elif eksik_alan_sayisi <= 2 or gunluk_calisma_suresi >= 4:
    print("REVIEW")
else:
    print("FLAGGED")