kullanicilar = {
    "admin": {
        "sifre": "1234",
        "rol": "admin"
    },
    "zübeyde": {
        "sifre": "4321",
        "rol": "normal"
    }
}

gorevler = [
    {"ad": "Ders çalış", "durum": "Bekliyor"},
    {"ad": "Kitap oku", "durum": "Bekliyor"},
    {"ad": "Spor yap", "durum": "Bekliyor"}
]


def giris_yap():
    while True:
        kullanici_adi = input("Kullanıcı Adı: ")
        sifre = input("Şifre: ")

        if kullanici_adi in kullanicilar:
            if kullanicilar[kullanici_adi]["sifre"] == sifre:
                print("\nGiriş başarılı.")
                return kullanicilar[kullanici_adi]["rol"]
            else:
                print("Şifre hatalı!\n")
        else:
            print("Kullanıcı bulunamadı!\n")


def gorevleri_goster():
    if len(gorevler) == 0:
        print("Liste boş!")
    else:
        for i, gorev in enumerate(gorevler):
            print(f"{i + 1}. {gorev['ad']} - {gorev['durum']}")


def gorev_ekle():
    yeni_gorev = input("Görev gir: ")

    gorev = {
        "ad": yeni_gorev,
        "durum": "Bekliyor"
    }

    gorevler.append(gorev)
    print("Görev eklendi.")


def gorev_sil():
    if len(gorevler) == 0:
        print("Liste boş!")
    else:
        gorevleri_goster()

        try:
            sil_no = int(input("Silinecek görev numarası: ")) - 1
            gorevler.pop(sil_no)
            print("Görev silindi.")
        except:
            print("Hatalı seçim!")


def gorev_tamamla():
    if len(gorevler) == 0:
        print("Liste boş!")
    else:
        gorevleri_goster()

        try:
            tamam_no = int(input("Tamamlanan görev numarası: ")) - 1
            gorevler[tamam_no]["durum"] = "Tamamlandı"
            print("Görev tamamlandı olarak işaretlendi.")
        except:
            print("Hatalı seçim!")


print("TO-DO LIST SISTEMINE HOS GELDINIZ")

rol = giris_yap()

while True:
    print("\n--- MENU ---")

    if rol == "admin":
        print("1- Görev Ekle")
        print("2- Görev Sil")
        print("3- Görevleri Göster")
        print("4- Çıkış")

        secim = input("Seçim: ")

        if secim == "1":
            gorev_ekle()
        elif secim == "2":
            gorev_sil()
        elif secim == "3":
            gorevleri_goster()
        elif secim == "4":
            print("Çıkış yapıldı.")
            break
        else:
            print("Geçersiz seçim!")

    else:
        print("1- Görevleri Görüntüle")
        print("2- Tamamlandı İşaretle")
        print("3- Çıkış")

        secim = input("Seçim: ")

        if secim == "1":
            gorevleri_goster()
        elif secim == "2":
            gorev_tamamla()
        elif secim == "3":
            print("Çıkış yapıldı.")
            break
        else:
            print("Geçersiz seçim!")

print("\nİyi günler!")