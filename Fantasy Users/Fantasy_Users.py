class Player:
    def __init__(self, name, rost, position_elig, cost, age):
        self.name = name
        self.rost = rost
        self.position_elig = position_elig
        self.cost = cost
        self.age = age

        self.seasons = {}

#need better way to project what a played will average. need to consider their trends. are they starting to have an increase in fpts in recent games?     
#    def projected_avg(self):
#        recent = self.seasons["2026-2027"]["avg_fpts"]
#        previous = self.seasons["2025-2026"]["avg_fpts"]
#        return (recent + (recent-previous)*(.12))

    def expected_games_played(self):
        recent = self.seasons["2026-2027"]["games_played"]/self.seasons["2026-2027"]["games _available"]
        previous = self.seasons["2025-2026"]["games_played"]/self.seasons["2025-2026"]["games_available"]
        avg = recent * 0.65 + previous * 0.35
        return int(82*avg)

#    def projected_total(self, expected_games):
#        return self.projected_avg() * expected_games

scottie_barnes = Player(
    "Scottie Barnes",
    99.7, 
    ["sf", "sg", "f", "g", "util"],
    49,
    25
 )

scottie_barnes.seasons = {
    "2025-2026": {
       "avg_fpts": 44.2,
       "total_fpts": 3532,
       "games_played": 80,
       "games_available": 82
     },

    "2026-2027": {
        "avg_fpts": 51.4,
        "total_fpts": 926,
        "games_played": 18,
        "games_available": 23
     }
 }

#print(scottie_barnes.projected_avg())
#print(scottie_barnes.projected_total(scottie_barnes.expected_games_played()))

#this is where AI does everything

import requests

url = "https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/athletes/4433134/gamelog"
response = requests.get(url)
print(response.status_code)
data = response.json()
print(data.keys())
#print(data["events"])
first_game = next(iter(data["events"].values()))
print(first_game.keys())