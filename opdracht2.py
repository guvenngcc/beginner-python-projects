# Project 2: Age Check
# Practice input, type conversion, and conditions.
# Ask the user for their age.
# If under 18 → print “You are not an adult”.
# Else → print “You are an adult”.
# Ask for birth year and calculate age (use 2025).
print("Leeftijd Check")
geboortejaar = int(input("Wat is je geboortejaar?:"))
leeftijd = 2025 - geboortejaar
if leeftijd < 18:
    print("Je bent geen volwassene")
else: 
    print("Je bent een volwassene")