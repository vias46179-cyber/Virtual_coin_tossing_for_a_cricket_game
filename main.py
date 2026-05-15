tell_heads_or_tails = int(input("Are you ready the toss.Choose number 0 for heads heads and 1 for tails\n"))
if tell_heads_or_tails == 0 :
    print("okay you said heads")
else:
    print("okay you said tails")

print("here we go for the toss\n and the coin goes for....")
import random
tossed_coin_result = random.randint(0,1)
if tossed_coin_result == 0:
    print("Heads")
else :
    print("Tails")

if tell_heads_or_tails == tossed_coin_result:
    z=input("Great you wanna go batting or you wanna bowl\n")
    print(f"Allright so the team captain has chosen to {z}")

else :
    y = input("let me ask the otherside captain .Captain you wanna bat or bowl")
    print(f"The captain has chosen to {y}")
