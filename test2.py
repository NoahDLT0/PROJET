decalage = 6

with open(r"C:\Users\noahd\Desktop\malwarepython\fichier_chiffre.txt", "r",) as fichier:
    texte = fichier.read()

texte_chiffre = ""
for caractere in texte:
    texte_chiffre += chr(ord(caractere) - decalage)

with open("fichier_chiffre.txt", "w") as fichier:
    fichier.write(texte_chiffre)