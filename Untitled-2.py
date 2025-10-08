print("Välkommen till quizet om programmeringens historia!")
print("Svara genom att skriva a, b eller c.\n")

poäng = 0

frågor = [
    {
        "fråga": "Fråga 1: Vem räknas som världens första programmerare?",
        "alternativ": ["a) Ada Lovelace", "b) Grace Hopper", "c) Margaret Hamilton"],
        "rätt": "a"
    },
    {
        "fråga": "Fråga 2: Vilket årtionde byggdes de första datorerna?",
        "alternativ": ["a) 1920-talet", "b) 1940-talet", "c) 1960-talet"],
        "rätt": "b"
    },
    {
        "fråga": "Fråga 3: Vem utvecklade programmeringsspråket COBOL?",
        "alternativ": ["a) Steve Jobs", "b) Grace Hopper", "c) Bill Gates"],
        "rätt": "b"
    },
    {
        "fråga": "Fråga 4: Vilken NASA-programmerare bidrog till månlandningen?",
        "alternativ": ["a) Ada Lovelace", "b) Margaret Hamilton", "c) Alan Turing"],
        "rätt": "b"
    },
    {
        "fråga": "Fråga 5: Vilka två företag låg bakom PC-revolutionen?",
        "alternativ": ["a) Apple och Microsoft", "b) Google och Facebook", "c) IBM och Nokia"],
        "rätt": "a"
    }
]
for f in frågor:
    print(f["fråga"])
    for alt in f["alternativ"]:
        print(alt)
    svar = input("Ditt svar (a, b eller c): ")
    if svar == f["rätt"]:
        print("Du fick Rätt!")
        poäng +=1
    else:
      print(f"DU FICK FEL! Rätt svar är {f['rätt']}.\n")



print("Quizet är slut!")
print("Du fick", poäng, "av 5 poäng.")