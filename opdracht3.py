# Project 3: Word Analysis Tool
# Practice string methods, loops, conditions, lists, and sets.
# # Ask the user for a sentence.

# Analyze:

# Character count (excluding spaces)
# Word count
# Unique words (set)
# Longest word
#  Hint: Use split(), len(), set().
cumle = input("Bir cumle giriniz:")
print(cumle)
karaktersayisi = len(cumle)
print("Karakter sayisi (boşluklar dahil):", karaktersayisi)
print("Karakter sayisi (boşluklar hariç):", karaktersayisi - cumle.count(" "))
kelimeler=cumle.split()
print("Kelime sayisi:", len(kelimeler))
essizKelimeler=set(cumle.split())
print("Eşsiz kelimeler:", essizKelimeler)