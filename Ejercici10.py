print("""Chosse the candidate for pesident:
        write ¨A¨  for team RED
        write ¨B¨  for team GREEN
        write ¨C¨  for team BLUE\n""")

vote = input("Write your decison:  ")

if vote.upper() == "A":
    print("\nyou voted for the team RED")

if vote.upper() == "B":
    print("\nyou voted for the team GREEN")

if vote.upper() == "C":
    print("\nYou voted for the team BLUE")

else:
    print("\nwrong opcion")


