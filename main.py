import random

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

# Horse Creation
print("Your horse has speed and agility stats (1-6 for each stats). Points from each stat combined must add up to 8 points in total.")
def horse_stats_assign():
    while True:
        speed = input_int("How much speed will your horse have?(1-6)")
        stamina = input_int("How much stamina will your horse have?(1-6)")
        if 1 <= stamina <= 6 and 1<= speed <= 6 and stamina + speed == 8:
            return stamina, speed

player_horse["speed"], player_horse["stamina"] = horse_stats_assign()
player_horse["name"] = input("What is your horse's name?")

print(player_horse["name"].capitalize())


def npc_horse():
    speed = random.randint(1,6)
    horse_names = ["Amalia", "Noah", "William", "August", "Scout", "Chip", "Leo", "Flash", "Angus", "Baldour", "Lillemann", "Casper", "Felix", "Thor the Boar Destroyer", "Blixten", ]
    npc_horse_x = {
        "name": random.choice(horse_names),
        "speed": speed,
        "stamina": 8 - speed
    }
    return npc_horse_x

# Creation

def game_turn():
    player_speed = player_horse["speed"] + random.randint(1,6)
    player_stamina =  random.ranint(1,6) - player_horse["stamina"]
    if player_stamina > 0:
        player_speed -= player_stamina
    npc_speed = npc_horse["speed"] + random.randint(1,6)
    npc_stamina = random.randint(1,6) - npc_horse["stamina"]
    if npc_stamina > 0:
        npc_speed -= npc_stamina
    print(f"The Player's horse {player_horse['name']} runs {player_horse['speed']} meters!")
    print(f"Opponent's Horse {npc_horse["name"]} runs {npc_speed} meters!")

    for i in range(10):
        game_turn()