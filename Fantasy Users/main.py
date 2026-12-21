#do players do better against teams under .500?
import requests

teams_below_500 = {"PHX", "NO", "UTAH", "LAC", "SAC", "CHI", "IND", "CLE", "TOR", "BKN", "WSH", "CHA", "MIL"}

jaden_mcdaniels_id = 4431671

def calc_fpts(player_id, month, game_num):
    URL = f"https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/athletes/{player_id}/gamelog"
    data = requests.get(URL).json()

    stat_line = data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"]
    print(stat_line)

    game_id = data["seasonTypes"][0]["categories"][month]["events"][game_num]["eventId"]
    opponent_team_abv = data["events"][game_id]["opponent"]["abbreviation"]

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
    return opponent_team_abv, total_fpts

month = {"december": 0, "november": 1, "october": 2}
 
def avg_fpts(player_id):
    URL = f"https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/athletes/{player_id}/gamelog"
    data = requests.get(URL).json()

    total_fpts_against_teams_below_500 = games_played_against_below_500_teams = total_fpts_against_teams_above_500 = games_played_against_above_500_teams = 0

    for i in range(3):      #0,1,2
        for ix in range(len(data["seasonTypes"][0]["categories"][i]["events"])):        #say 5 games in december, or wtv month. len of the list gives 5. range gives 0,1,2,3,4
            x, y = calc_fpts(player_id, i, ix)
            if x in teams_below_500:
                total_fpts_against_teams_below_500 += y
                games_played_against_below_500_teams += 1
            else:
                total_fpts_against_teams_above_500 += y
                games_played_against_above_500_teams += 1

    avg_against_bad_teams = total_fpts_against_teams_below_500/games_played_against_below_500_teams
    avg_against_good_teams = total_fpts_against_teams_above_500/games_played_against_above_500_teams
    return avg_against_bad_teams, avg_against_good_teams

def comparison(fpts_against_bad_teams, fpts_against_good_teams):
    if fpts_against_bad_teams > fpts_against_good_teams:
        return f"Plays better against teams below 500. Bad: {fpts_against_bad_teams} vs Good: {fpts_against_good_teams}"
    elif fpts_against_bad_teams < fpts_against_good_teams:
        return f"Plays better against teams above 500. Good: {fpts_against_good_teams} vs Bad: {fpts_against_bad_teams}"
    else:
        return f"No difference in production against teams below v above 500."

#x, y = calc_fpts(5037871, 0, 0)
#print(x)
#print(y)

avg_against_bad_teams, avg_against_good_teams = avg_fpts(jaden_mcdaniels_id)
print(f"Jaden McDaniels average fpts against bad teams: {avg_against_bad_teams}.")
print(f"Jaden McDaniels average fpts against bad teams: {avg_against_good_teams}.")
print(comparison(avg_against_bad_teams, avg_against_good_teams))

scottie_id = 4433134
x,y = avg_fpts(scottie_id)
print(comparison(x,y))

jmurray_id = 3936299
m, n = avg_fpts(3936299)
print(comparison(m,n))

yaxel_id = 5175737
l, o = avg_fpts(5175737)
print(comparison(l,o))

#next steps: 1) plot data using matplotlib? 2) save data? in db or json? 3) stats/hypothesis test... 4) use results from 3 to build prediction model/assistant... + ML ?