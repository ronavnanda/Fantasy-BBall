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