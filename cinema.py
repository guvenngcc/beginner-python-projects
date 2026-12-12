# movies = {}
# snack_menu = {
#     "Popcorn (Large)": 6.00,
#     "Cola": 3.50,
# }
# customer_history = {}
# current_order = None

# while True:
#     print("\n--- Downtown Cinema ---")
#     print("1. Add Movie")
#     print("2. Find Movies")
#     print("3. Book Tickets")
#     print("4. Add Snack")
#     print("5. Checkout")
#     print("6. Customer History")
#     print("7. Popularity Report")
#     print("8. Exit")

#     choice = input("Select an option: ").strip()

#     if choice == "1":
#         print("Add Movie selected")
#     elif choice == "2":
#         print("Find Movies selected")
#     elif choice == "3":
#         print("Book Tickets selected")
#     elif choice == "4":
#         print("Add Snack selected")
#     elif choice == "5":
#         print("Checkout selected")
#     elif choice == "6":
#         print("Customer History selected")
#     elif choice == "7":
#         print("Popularity Report selected")
#     elif choice == "8":
#         print("Goodbye!")
#         break
#     else:
#         print("Invalid option. Please choose 1-8.")


movies = {}

def film_ekle():

    isim = input("Film adi: ")                                  #film adini aliyoruz

    if isim in movies:
        print("Bu film zaten kayitli!")
        return
    
    
    turler = []
   
    while True:
        tur = input("Film turunu girin: ").lower()              #turleri aliyoruz.

        if tur not in turler:
            turler.append(tur)
        else:
            print("Bu tur zaten eklenmis!")

        devam = input("Baska tur eklemek ister misiniz? (e/h): ")

        if devam.lower() == "h":
            break

    print("Film turleri:", turler)
    
    seans_sayisi = int(input("Kac seans olacak? "))     #seans sayisini aliyoruz.

    showtimes = []

    for i in range(seans_sayisi):                   #seans bilgilerini aliyoruz.

        print(f"\n{i + 1}. seans bilgileri")

        saat = input("Seans saati: ")
        fiyat = float(input("Bilet fiyati: "))
        kapasite = int(input("Salon kapasitesi: "))

        seans = {
            "time": saat,
            "price": fiyat,
            "total_seats": kapasite,
            "available_seats": kapasite
        }

        showtimes.append(seans)

    movies[isim] = {
        "genres": turler,
        "showtimes": showtimes,
        "tickets_sold": 0
    }

    print(f"\n{isim} basariyla eklendi!")


def film_listele():

    if len(movies) == 0:
        print("Henuz film yok.")
        return

    for isim in movies:
        film = movies[isim]

        print("\nFilm:", isim)
        print("Turler:", film["genres"])

        for seans in film["showtimes"]:
            print("  Saat:", seans["time"],
                  "| Fiyat:", seans["price"],
                  "| Bos koltuk:", seans["available_seats"])
def tur_ara():

    aranan = input("Aranacak tur: ").lower()

    bulundu = False                      

    for isim in movies:
        film = movies[isim]

        for tur in film["genres"]:
            if tur == aranan:
                print("-", isim)
                bulundu = True

    if bulundu == False:
        print("Sonuc yok.")



def bilet_rezerve_et():

    global current_order                                        # Kayitli film var mi?

                                                                
    if not movies:
        print("Henuz kayitli film bulunmuyor.")
        return

                                                                
    print("\n   FILMLER  ")                          # Filmleri listele

    film_listesi = list(movies.keys())

    for i, film in enumerate(film_listesi, start=1):
        print(f"{i} - {film}")                                       # Film secimi

                                                                   
    secim = input("Izlemek istediginiz filmin numarasini girin: ")

    if not secim.isdigit():
        print("Gecersiz secim!")
        return

    secim = int(secim)

    if secim < 1 or secim > len(film_listesi):
        print("Boyle bir film bulunmuyor!")
        return

    film_adi = film_listesi[secim - 1]                      # Secilen filmin seanslari

                                                                
    showtimes = movies[film_adi]["showtimes"]

    if not showtimes:
        print("Bu film icin seans bulunmuyor.")
        return

    print(f"\n===== {film_adi} SEANSLARI =====")

    for i, seans in enumerate(showtimes, start=1):
        print(
            f"{i} - {seans['time']} | "
            f"${seans['price']:.2f} | "
            f"Bos koltuk: {seans['available_seats']}"
        )

    
    secim = input("Seans numarasini girin: ")                   # Seans secimi

    if not secim.isdigit():
        print("Gecersiz secim!")
        return

    secim = int(secim)

    if secim < 1 or secim > len(showtimes):
        print("Boyle bir seans bulunmuyor!")
        return

    seans = showtimes[secim - 1]                                # Bilet sayisi

                                                                        
    miktar = input("Kac bilet istiyorsunuz? ")

    if not miktar.isdigit() or int(miktar) <= 0:
        print("Gecerli bir bilet sayisi girin!")
        return

    miktar = int(miktar)

    
    if miktar > seans["available_seats"]:               # Bos koltuk kontrolu
        print("Yeterli bos koltuk yok!")
        return

    
    current_order = {                                   # Siparisi kaydet
        "movie": film_adi,
        "showtime": seans["time"],
        "ticket_quantity": miktar,
        "ticket_price": seans["price"]
    }

    print("\nRezervasyon siparise eklendi!")
    print("Film:", film_adi)
    print("Seans:", seans["time"])
    print("Bilet sayisi:", miktar)
    print("Bilet fiyati:", seans["price"])





while True:
    print("\n1. Film ekle")
    print("2. Filmleri listele")
    print("3. Ture gore ara")
    print("4. Bilet al")
    print("0. Cikis")

    secim = input("Secim: ")

    if secim == "1":
        film_ekle()
    elif secim == "2":
        film_listele()
    elif secim == "3":
        tur_ara()
    elif secim == "4":
        bilet_rezerve_et() 
    elif secim == "0":
        break
    else:
        print("Gecersiz secim!")

