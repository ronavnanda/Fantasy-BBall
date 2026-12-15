import math

def calc_games_played(players_data, name_one, season):
    if players_data[name_one][season]["Average FPTS"] == 0:
        return 0
    else:
        x = players_data[name_one][season]["Total FPTS"]/players_data[name_one][season]["Average FPTS"]
        return math.ceil(x)


players = {
    "Scottie Barnes": {
        "2025-2026": {
            "Average FPTS": 44.2,
            "Total FPTS": 3532
        },
        "2026-2027": {
            "Average FPTS": 51.4,
            "Total FPTS": 926
        }
    },
    "Anthony Edwards": {
        "2025-2026": {
            "Average FPTS": 44.7,
            "Total FPTS": 2729
        },
        "2026-2027":{
            "Average FPTS": 50.6,
            "Total FPTS": 202.5
        }
    }

}

name = "Scottie Barnes"
season = "2025-2026"
y = calc_games_played(players, name, season)
print(f"{name} played {y} games in {season}")