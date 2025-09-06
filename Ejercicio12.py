print("Programa para escribir ds palabras y detectar su rima\n")
word1 = input("\nWrite one word: ")
word2 = input("\nWrite the second word: ")

if len(word1) < 3 or len(word2) < 3:
    print("they dont can rim because ir a word whint menos of three strings\n")

elif word1[-3 : ] == word2[-3 : ]:
    print("\nLas palabras riman ")

if word1[-2 : ] == word2[-2 : ]:
    print("\nlas palabras riman un poco")

elif word1[-3 : ] != word2[-3 : ] or word1[-2 : ] != word2[-2 : ]:
    print("\nThe words dont rim")