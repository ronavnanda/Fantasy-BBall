class Player:
    def __init__(self, name, minutes, fgm, fga, ftm, fta, ftmi, three_pm, reb, ast, stl, blk, to, pts, rost, avg_fpts):
        self.name = name
        self.minutes = minutes
        self.fgm = fgm
        self.fga = fga
        self.ftm = ftm
        self.fta = fta
        self.ftmi = ftmi
        self.three_pm = three_pm
        self.reb = reb
        self.ast = ast
        self.stl = stl
        self.blk = blk
        self.to = to
        self.pts = pts
        self.rost = rost
        self.avg_fpts = avg_fpts

scottie_barnes = Player("Scottie Barnes", 35.3, 11.6, 22.8, 4.5, 6.1, 1.6, 1.0, 7.0, 5.7, 1.7, 1.2, 2.9, 28.7, 99.7, 51.4)
anthony_edwards = Player("Anthony Edwards", 33.8, 12.5, 26.0, 3.8, 5.0, 1.3, 4.5, 4.8, 3.5, 2.0, 0.8, 3.5, 33.3, 98.6, 50.6)
tyrese_haliburton = Player("Tyrese Haliburton", 27.9, 7.3, 14.6, 3.4, 3.9, 0.4, 2.9, 3.6, 8.0, 0.9, 0.7, 1.9, 20.9, 98.6, 42.8)
donovan_mitchell = Player("Donovan Mitchell", 33.7,9.3,18.9,4.4,5.5,1.1,2.6,4.5,5.1,1.5,0.5, 2.9, 25.6, 99.9, 42.2)
tyrese_maxey = Player("Tyrese Maxey", 35.3,8.0,17.3,6.6,7.4,0.8,2.0,3.4,5.4,1.3,0.5, 2.0, 24.6, 99.9, 40.0)

players = [
    scottie_barnes,
    anthony_edwards,
    tyrese_haliburton,
    donovan_mitchell,
    tyrese_maxey
]

minutes_leader = max(players, key = lambda x: x.minutes)
print(f"Minutes Played Leader: {minutes_leader.name}, averaging {minutes_leader.minutes} minutes played.")

fgm_leader = max(players, key = lambda x: x.fgm)
print(f"Field Goals Made Leader: {fgm_leader.name}, averaging {fgm_leader.fgm} field goals made.")

fga_leader = max(players, key = lambda x:x.fga)
print(f"Field Goals Attempted Leader: {fga_leader.name}, averaging {fga_leader.fga} field goals attempted.")

ftm_leader = max(players, key = lambda x:x.ftm)
print(f"Free Throw Made Leader: {ftm_leader.name}, averaging {ftm_leader.ftm} free throws made.")

fta_leader = max(players, key = lambda x:x.fta)
print(f"Free Throw Attempted: {fta_leader.name}, averaging {fta_leader.fta} free throws attempted.")

least_ftmi = min(players, key = lambda x:x.ftmi)
print(f"Least Free Throws Missed: {least_ftmi.name}, averaging {least_ftmi.ftmi} free throws missed.")

three_pm_leader = max(players, key = lambda x:x.three_pm)
print(f"Three Points Made Leader: {three_pm_leader.name}, averaging {three_pm_leader.three_pm} three points made.")

reb_leader = max(players, key = lambda x:x.reb)
print(f"Rebounds Leader: {reb_leader.name}, averaging {reb_leader.reb} rebounds.")

ast_leader = max(players, key = lambda x:x.ast)
print(f"Assists Leader: {ast_leader.name}, averaging {ast_leader.ast} assists.")

stl_leader = max(players, key = lambda x:x.stl)
print(f"Steals Leader: {stl_leader.name}, averaging {stl_leader.stl} steals.")

blk_leader = max(players, key = lambda x:x.blk)
print(f"Blocks Leader: {blk_leader.name}, averaging {blk_leader.blk} blocks.")

to_leader = min(players, key = lambda x:x.to)
print(f"Least turnovers: {to_leader.name}, averaging {to_leader.to} turnovers.")

points_leader = max(players, key = lambda x: x.pts)
print(f"Points Scored Leader: {points_leader.name}, averaging {points_leader.pts} points.")

rost_leader = max(players, key = lambda x: x.rost)
print(f"Percent Rostered Leader: {rost_leader.name}, at {rost_leader.rost}% rostered.")

avg_fpts_leader = max(players, key = lambda x: x.avg_fpts)
print(f"Average Fantasy Points Leader: {avg_fpts_leader.name}, averaging {avg_fpts_leader.avg_fpts} fantasy points.")