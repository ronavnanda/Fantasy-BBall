#do players do better against teams under .500?
import requests

below_500 = {"PHX", "NO", "UTAH", "LAC", "SAC", "CHI", "IND", "CLE", "TOR", "BKN", "WSH", "CHA", "MIL"}

jmc = 4431671

def calc_fpts(player_id, month, game_num):
    URL = f"https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/athletes/{player_id}/gamelog"
    data = requests.get(URL).json()

    stat_line = data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"]
    print(stat_line)

    game_id = data["seasonTypes"][0]["categories"][month]["events"][game_num]["eventId"]
    op_team_abv = data["events"][game_id]["opponent"]["abbreviation"]

    #0 = mins, 1 = fg ratio, 2 = fg%, 3 = 3pt, 4 = 3pt%, 5 = ft, 6 = ft%, 7 = reb, 8 = ast, 9 = blk, 10 = stl, 11 = fouls, 12 = to, 13 = pts
    fgm_fpts = int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][1].split("-")[0])*2
    fga_fpts = int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][1].split("-")[1])*(-1)
    ftm_fpts = int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][5].split("-")[0])*(1)
    fta_fpts = int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][5].split("-")[1])*(-1)
    ftmi_fpts = (int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][5].split("-")[1])-int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][5].split("-")[0]))*(-1)
    three_pm_fpts = int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][3].split("-")[0])*(1)
    reb_fpts = int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][7])*1.5
    ast_fpts = int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][8])*1.5
    stl_fpts = int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][10])*4
    blk_fpts = int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][9])*4
    to_fpts = int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][12])*(-2)
    pts_fpts = int(data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"][13])

    total_fpts = ast_fpts + reb_fpts + stl_fpts + blk_fpts + to_fpts + pts_fpts + fgm_fpts + fga_fpts + ftm_fpts + fta_fpts + ftmi_fpts + three_pm_fpts
    return op_team_abv, total_fpts

#next ideas.. create a fn that calculates fpts. then create another fn that calculates below_500 avg, above_500 avg, and avg. then prolly use smth to visualize..

month = {"december": 0, "november": 1, "october": 2}
 
def avg_fpts(player_id):
    URL = f"https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/athletes/{player_id}/gamelog"
    data = requests.get(URL).json()

    btotal = bcounter = atotal = acounter = 0

    for i in range(3):      #0,1,2
        for ix in range(len(data["seasonTypes"][0]["categories"][i]["events"])):        #say 5 games in december, or wtv month. len gives 5. range gives 0,1,2,3,4
            x, y = calc_fpts(player_id, i, ix)
            if x in below_500:
                btotal += y
                bcounter += 1
            else:
                atotal += y
                acounter += 1

    b_avg = btotal/bcounter
    a_avg = atotal/acounter
    return b_avg, a_avg


#x, y = calc_fpts(5037871, 0, 0)
#print(x)
#print(y)

b, a = avg_fpts(jmc)
print(b)
print(a)