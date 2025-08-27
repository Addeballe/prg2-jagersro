from random import randint

# spelaren får valet att namnge sin häst
# en lista med hästarnas namn printas med spelarens häst (anouncement)

# hästarnas stats rullas och ges till de individuella hästarna

# spelaren får välja om det antingen ska vara ett spel på 1000m eller 2000m
# det blir då antingen 100 eller 200 rundor där speed minskas beroende på stamina där speed inte kan bli mindre än 5

player_horse = {
    "name": "",
    "speed": 0,
    "stamina": 0
}

def input_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Enter a number.")


player_horse["name"] = input("What is your horse's name?")
print("Your horse has speed and agility stats, with 6 points to use for each and 8 max combined.")
while (player_horse["speed"] + player_horse["stamina"]) != 8:
    while player_horse["speed"] < 1 or player_horse["speed"] > 6:
        player_horse["speed"] = input_int("How fast is your hose?(1-6)")
    while player_horse["stamina"] < 1 or player_horse["stamina"] > 6:
        player_horse["stamina"] = input_int("How much stamina does your horse have?(1-6)")
print(player_horse)