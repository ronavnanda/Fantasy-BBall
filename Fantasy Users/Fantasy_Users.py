class Player:
    def __init__(self, name, rost, position_elig, cost, age):
        self.name = name
        self.rost = rost
        self.position_elig = position_elig
        self.cost = cost
        self.age = age

        self.seasons = {}
    
    def projected_avg(self):
        recent = self.seasons["2026-2027"]["avg_fpts"]
        previous = self.seasons["2025-2026"]["avg_fpts"]
        return (recent + (recent-previous)*(.12))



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
       "games_played": 80
     },
    "2026-2027": {
        "avg_fpts": 51.4,
        "total_fpts": 926,
        "games_played": 18
     }
 }

print(scottie_barnes.projected_avg())
