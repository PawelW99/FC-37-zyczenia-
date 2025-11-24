imie_odbiorcy = input("Podaj imię odbiorcy: ")
rok_urodzenia = input("Podaj rok urodzenia: ")
wiadomosc = input("Wpisz swoją wiadomość: ")
imie_nadawcy = input("Podaj swoje imię: ")

wiek = 2025 - int(rok_urodzenia)

print(f"{imie_odbiorcy}, wszystkiego najlepszego z okazji {wiek} urodzin!")
print(wiadomosc)
print(imie_nadawcy)
