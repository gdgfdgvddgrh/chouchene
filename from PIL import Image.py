from  import Image

# Ouvre une image JPEG
image = Image.open(r"C:\Users\Emna Chouchene\Downloads\1765074525152-364081388.jpeg")

# Affiche l'image avec le visualiseur par défaut
image.show()

# Affiche quelques infos sur l'image
print("Format :", image.format)  # Affiche JPEG
print("Taille :", image.size)
print("Mode :", image.mode)
