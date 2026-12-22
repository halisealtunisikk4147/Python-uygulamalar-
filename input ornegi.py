karisik_liste = ["elma", "armut", "elma", "muz", "armut", "çilek"]
benzersiz_liste = []

for meyve in karisik_liste:
    if meyve not in benzersiz_liste:
            benzersiz_liste.append(meyve)

            print("Tekrarsız liste:", benzersiz_liste)