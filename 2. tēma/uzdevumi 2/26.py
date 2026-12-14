
"""
Lielais skaitļu duelītis.
Autors: Elizabete Riekstiņa, 2026-12-14
Mērķis: pēc varoņa spēka un veiksmes izrēķināt dueļa punktus un zvaigznes.
"""

# Ievade: input() vienmēr dod tekstu, tāpēc skaitļus pārveido
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

# Aprēķins: spēks kvadrātā, lai stiprs varonis iegūst daudz vairāk
pamata_punkti = speks ** 2
punkti = pamata_punkti * veiksme
# Par katriem 10 pamata punktiem varonis saņem vienu zvaigzni
zvaigznes = pamata_punkti // 10
atlikums = pamata_punkti % 10

# Izvade
print(f"{vards} duelī iegūst {punkti:.1f} punktus!")
print(f"Zvaigznes: {zvaigznes}, pāri palikuši {atlikums} pamata punkti.")

