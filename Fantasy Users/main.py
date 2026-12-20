#do players do better against teams under .500?
import requests

jmc = 4431671
URL = f"https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/athletes/{jmc}/gamelog"
data = requests.get(URL).json()



december = 0
game_num = 0

stat_line = data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"]
print(f"Player Jaden McDaniels Game 1 State Line: {stat_line}")

game_id = data["seasonTypes"][0]["categories"][december]["events"][game_num]["eventId"]
game_info = data["events"][game_id]["opponent"]["abbreviation"]
print(game_info)

#0 = mins, 1 = fg ratio, 2 = fg%, 3 = 3pt, 4 = 3pt%, 5 = ft, 6 = ft%, 7 = reb, 8 = ast, 9 = blk, 10 = stl, 11 = fouls, 12 = to, 13 = pts
ast_fpts = int(data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"][8])*1.5
reb_fpts = int(data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"][7])*1.5
stl_fpts = int(data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"][10])*4
blk_fpts = int(data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"][9])*4
to_fpts = int(data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"][12])*(-2)
pts_fpts = int(data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"][13])
fgm_fpts = int(data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"][1].split("-")[0])*2
fga_fpts = int(data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"][1].split("-")[1])*(-1)
fta_fpts = int(data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"][5].split("-")[0])*(-1)
ftmi_fpts = (int(data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"][5].split("-")[1])-int(data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"][5].split("-")[0]))*(-1)
three_pm_fpts = int(data["seasonTypes"][0]["categories"][december]["events"][game_num]["stats"][3].split("-")[0])

total_fpts = ast_fpts + reb_fpts + stl_fpts + blk_fpts + to_fpts + pts_fpts + fgm_fpts + fga_fpts + fta_fpts + fta_fpts + ftmi_fpts + three_pm_fpts
print(f"Game one fantasy points: {total_fpts}")

below_500 = {"PHX", "NO", "UTAH", "LAC", "SAC", "CHI", "IND", "CLE", "TOR", "BKN", "WSH", "CHA", "MIL"}

#next ideas.. create a fn that calculates fpts. then create another fn that calculates below_500 avg, above_500 avg, and avg. then prolly use smth to visualize..