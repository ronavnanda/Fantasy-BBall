import json

video_games = {
    "F1: 2023": {
        "hours_played": 313
    },
    "Roblox": {
        "hours_played": 5000 
    },
    "Microsoft Flight Simulator": {
        "hours_played": 11
    }
}

with open("data/video_games.json", "w") as file:
    json.dump(video_games, file, indent=2)

with open("data/video_games.json", "r") as file:
    loaded_games = json.load(file)
   
print(loaded_games)

#do players do better against teams under .500?

import requests

URL = "https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/athletes/4433134/gamelog"
data = requests.get(URL).json()

print(data["seasonTypes"][0].keys())

#for i, st in enumerate(data["seasonTypes"]):
#  print(i, st["displayName"])