import hashlib
import json
import os
import re

MASTER_DOSYA = "master.db"
KASA_DOSYA = "kasa.json"

def hashle(veri):
    return hashlib.sha256(veri.encode()).hexdigest()

def guvenlik_testi(parola):
    if len(parola) < 8:
        return False
    if not re.search("[A-Z]", parola):
        return False
    if not re.search("[a-z]", parola):
        return False
    if not re.search("[0-9]", parola):
        return False
    if not re.search("[!@#$%^&*()_+-=]", parola):
        return False
    return True

def parola_puani(parola):
    puan = 0
    if len(parola) >= 8:
        puan += 20
    if len(parola) >= 12:
        puan += 20
    if re.search("[A-Z]", parola):
        puan += 15
    if re.search("[a-z]", parola):
        puan += 15
    if re.search("[0-9]", parola):
        puan += 15
    if re.search("[!@#$%^&*()_+-=]", parola):
        puan += 15
    return puan

def sistem_kurulum():
    if not os.path.exists(MASTER_DOSYA):
        print("Sistem kurulumu")
        sifre = input("Ana sifre belirleyin: ")

        while not guvenlik_testi(sifre):
            print("Ana sifre guclu degil.")
            sifre = input("Yeni ana sifre belirleyin: ")

        with open(MASTER_DOSYA, "w", encoding="utf-8") as f:
            f.write(hashle(sifre))

        print("Sistem kuruldu.")

def giris_ekrani():
    with open(MASTER_DOSYA, "r", encoding="utf-8") as f:
        kayitli_hash = f.read()

    for hak in range(3, 0, -1):
        deneme = input(f"Ana sifre ({hak} hak): ")

        if hashle(deneme) == kayitli_hash:
            print("Giris basarili.")
            return True

        print("Hatali sifre.")

    print("Erisim engellendi.")
    return False

def verileri_yukle():
    if not os.path.exists(KASA_DOSYA):
        return {}

    try:
        with open(KASA_DOSYA, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}

def verileri_kaydet(veriler):
    with open(KASA_DOSYA, "w", encoding="utf-8") as f:
        json.dump(veriler, f, indent=4, ensure_ascii=False)

def kayit_ekle():
    veriler = verileri_yukle()

    site = input("Site adi: ")

    if site in veriler:
        print("Bu site zaten kayitli. Guncellemek icin 4. menuyu kullanin.")
        return

    kullanici = input("Kullanici adi: ")
    parola = input("Parola: ")

    if not guvenlik_testi(parola):
        print("Parola guvenli degil.")
        print("En az 8 karakter, buyuk harf, kucuk harf, rakam ve ozel karakter icermelidir.")
        return

    veriler[site] = {
        "kullanici": kullanici,
        "parola_hash": hashle(parola),
        "guvenlik_puani": parola_puani(parola)
    }

    verileri_kaydet(veriler)
    print("Kayit JSON dosyasina guvenli sekilde eklendi.")

def kayitlari_listele():
    veriler = verileri_yukle()

    if not veriler:
        print("Kayit bulunamadi.")
        return

    for site, bilgi in veriler.items():
        print(f"Site: {site}")
        print(f"Kullanici: {bilgi['kullanici']}")
        print("Parola: Gizli olarak hashlenmistir")
        print(f"Guvenlik Puani: {bilgi['guvenlik_puani']}")
        print("-" * 30)

def kayit_sil():
    veriler = verileri_yukle()
    site = input("Silinecek site adi: ")

    if site in veriler:
        del veriler[site]
        verileri_kaydet(veriler)
        print("Kayit silindi.")
    else:
        print("Boyle bir kayit bulunamadi.")

def kayit_guncelle():
    veriler = verileri_yukle()
    site = input("Guncellenecek site adi: ")

    if site not in veriler:
        print("Boyle bir kayit bulunamadi.")
        return

    yeni_kullanici = input("Yeni kullanici adi: ")
    yeni_parola = input("Yeni parola: ")

    if not guvenlik_testi(yeni_parola):
        print("Yeni parola guvenli degil.")
        return

    veriler[site] = {
        "kullanici": yeni_kullanici,
        "parola_hash": hashle(yeni_parola),
        "guvenlik_puani": parola_puani(yeni_parola)
    }

    verileri_kaydet(veriler)
    print("Kayit guncellendi.")

def json_goster():
    veriler = verileri_yukle()
    print(json.dumps(veriler, indent=4, ensure_ascii=False))

def uygulama():
    sistem_kurulum()

    if not giris_ekrani():
        return

    while True:
        print("\n--- Parola Yoneticisi ---")
        print("1. Kayit Ekle")
        print("2. Kayitlari Listele")
        print("3. Kayit Sil")
        print("4. Kayit Guncelle")
        print("5. JSON Ciktisini Goster")
        print("6. Cikis")

        secim = input("Islem secin: ")

        if secim == "1":
            kayit_ekle()
        elif secim == "2":
            kayitlari_listele()
        elif secim == "3":
            kayit_sil()
        elif secim == "4":
            kayit_guncelle()
        elif secim == "5":
            json_goster()
        elif secim == "6":
            print("Program kapatildi.")
            break
        else:
            print("Gecersiz secim.")

if __name__ == "__main__":
    uygulama()