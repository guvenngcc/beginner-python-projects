
 
library = {
    "python101": "Mevcut",
    "datascience": "Mevcut",
    "algorithms": "Mevcut"
}

mevcutKitaplar = set()
oduncAlinanKitaplar = set()
print("Kutuphane Programina hosgeldiniz!")
print("Mevcut kitaplar:")

for kitap, durum in library.items():
    print(kitap, "-", durum)

while True:
    print("Ne yapmak istiyorunuz?:")

    print("1 - Kitap ekle:")
    print("2 - Odunc al")
    print("3 - iade et")
    print("4 - Tum kitaplari goster:")
    print("5 - Cikis yap")
    
    secim = input("Bir secim yapin: ")
    if secim == "1":
        kitap = input("Kitap adini girin: ").strip().lower()
        if kitap in library and library[kitap] == "Mevcut":
            print("bu kitap zaten mevcut!")
        else:
            library[kitap] = "Mevcut"
            mevcutKitaplar.add(kitap)
            print("Kitap basariyla eklendi!")
    if secim == "2":
        kitap = input("Kitap adini girin:")
        if kitap in library and library[kitap] == "Mevcut":
            library[kitap] = "Odunc alindi"
            oduncAlinanKitaplar.add(kitap)
            print("Kitap basariyla odunc alindi!")
        elif kitap in library and library[kitap] == "Odunc alindi":
            print("Bu kitap zaten odunc alinmis.")
        else:
            print("Kitap bulunamadi!")
    if secim == "3":
        kitap = input("Kitap adini girin:")
        if kitap in library and library[kitap] == "Odunc alindi":
            library[kitap] = "Mevcut"
            oduncAlinanKitaplar.remove(kitap)
            print("kitap basariyla iade edildi!")
        else:
            print("Kitap bulunamadi veya odunc alinmamistir!")
    if secim == "4":
        print("Tum Kitaplar:")
        for kitap, durum in library.items():
            print(kitap, "-", durum)
    if secim == "5":
        print("Cikis yapiliyor...")
        break
            