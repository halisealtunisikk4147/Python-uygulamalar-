
        cumle = input("Bir cümle yazınız: ")
        sesli_harfler = "aeıioöuüAEIİOÖUÜ"

        kelimeler = cumle.split()
        sesli_sayisi = 0

        for harf in cumle:
            if harf in sesli_harfler:
                    sesli_sayisi += 1

                    print(f"Toplam kelime sayısı: {len(kelimeler)}")
                    print(f"Toplam sesli harf sayısı: {sesli_sayisi}")ana_metin = input("Metni giriniz: ")
                    aranan = input("Değiştirmek istediğiniz kelime: ")
                    yeni = input("Yerine yazılacak kelime: ")

                    if aranan in ana_metin:
                        guncel_metin = ana_metin.replace(aranan, yeni)
                            print("Güncellenmiş metin:", guncel_metin)
                            else:
                                print(f"'{aranan}' kelimesi metin içinde bulunamadı.") 