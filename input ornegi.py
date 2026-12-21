
        cumle = input("Bir cümle yazınız: ")
        sesli_harfler = "aeıioöuüAEIİOÖUÜ"

        kelimeler = cumle.split()
        sesli_sayisi = 0

        for harf in cumle:
            if harf in sesli_harfler:
                    sesli_sayisi += 1

                    print(f"Toplam kelime sayısı: {len(kelimeler)}")
                    print(f"Toplam sesli harf sayısı: {sesli_sayisi}")
