
# Tiks ievadīts spēlētāja vārds, grūtības pakāpe un uzbrukuma jauda.
# Attiecīgi tiks apstrādāts, kāds ir dzīvību skaits atkarībā no izvēlētās grūtības pakāpes.
# Tiks aprēķināti punkti un iegūtais rezultāts atkarībā no izvēlētās grūtības pakāpes, uzbrukuma jaudas, dzīvību skaita un iegūtajiem punktiem.
# Izvadīti tiks iegūtie punkti un iegūtais rezultāts.

# 1. tests (parasts rezultāts)
sakotnejie_punkti = 5
pretinieki = 2
punkti = (sakotnejie_punkti * 10) + (pretinieki * 50)
print("1. testa punkti:", punkti)  # Jāizvada 150

# 2. tests (ja neko nesavāc - pārbaudām ar 0)
sakotnejie_punkti = 0
pretinieki = 0
punkti = (sakotnejie_punkti * 10) + (pretinieki * 50)
print("2. testa punkti:", punkti)  # Jāizvada 0

# 3. tests (liels rezultāts)
sakotnejie_punkti = 20
pretinieki = 4
punkti = (sakotnejie_punkti * 10) + (pretinieki * 50)
print("3. testa punkti:", punkti)  # Jāizvada 400








# Formulu ir vērts pārbaudīt ar iepriekš zināmiem skaitļiem, lai pārliecinātos, ka spēles punktu skaitīšanas loģika (piemēram, bonusi un iekavas) strādā pareizi, pirms pievienojam lietotāja ievadi. 
