#Project 1: Favorite Movie List
# Practice lists, input, and string basics.
# Ask the user for 3 favorite movies.
# Save them in a list.
# Print:
# Full list
# First movie
# Last movie
# Number of movies
#  Hint: Use len(), list[index].
# Kullanıcıdan 3 tane favori film alalım


print("Welke films vind jouw het leukst?: ")
film1=input("Allereerst, wat is jouw fovorite film?: ")
film2=input("Wat is jouw tweede favorite film?: ")
film3=input("Wat is joue derde favorite film?: ")

print(f"Jouw favorite films zijn {film1}, {film2} en {film3}.")

deFavoriteFilms=[film1, film2, film3]
print(deFavoriteFilms)
print(f"Number of favorite films: {len(deFavoriteFilms)}")
print(f"First movie: {deFavoriteFilms[0]}")
print(f"Last movie: {deFavoriteFilms[-1]}")

print(deFavoriteFilms[0])
print(deFavoriteFilms[1])
print(deFavoriteFilms[2])