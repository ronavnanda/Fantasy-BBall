#do players do better against teams under .500?
import requests

teams_below_500 = {"PHX", "NO", "UTAH", "LAC", "SAC", "CHI", "IND", "CLE", "TOR", "BKN", "WSH", "CHA", "MIL"}

def calc_fpts(data, month, game_num):
    stat_line = data["seasonTypes"][0]["categories"][month]["events"][game_num]["stats"]
    #print(stat_line)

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
 
def avg_fpts(player_id):
    URL = f"https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/athletes/{player_id}/gamelog"
    data = requests.get(URL).json()

    total_fpts_against_teams_below_500 = games_played_against_below_500_teams = total_fpts_against_teams_above_500 = games_played_against_above_500_teams = 0

    for i in range(len(data["seasonTypes"][0]["categories"])):      #0,1,2 if they played Dec, Nov, Oc. I changed from 3 cuz that assumed a player played in December, November, and October. However when running Edwards and Ingrams data_collection, they did not play those months so the method broke.
        #test case for Anthony edwards passed. Since he only played first 4 games of season, not in december. so for the script to work accounting for the fact that Edwards did not play in december that is great. Also Ingram was a test case because he missed start of season. Both passed
        for ix in range(len(data["seasonTypes"][0]["categories"][i]["events"])):        #say 5 games in december, or wtv month. len of the list gives 5. range gives 0,1,2,3,4
            x, y = calc_fpts(data, i, ix)
            if x in teams_below_500:
                total_fpts_against_teams_below_500 += y
                games_played_against_below_500_teams += 1
            else:
                total_fpts_against_teams_above_500 += y
                games_played_against_above_500_teams += 1
    if games_played_against_above_500_teams == 0 or games_played_against_below_500_teams == 0:
        return 0, 0, 0

    total_games_played = games_played_against_below_500_teams+games_played_against_above_500_teams

    avg_against_bad_teams = round(total_fpts_against_teams_below_500/games_played_against_below_500_teams, 2)
    avg_against_good_teams = round(total_fpts_against_teams_above_500/games_played_against_above_500_teams, 2)
    return avg_against_bad_teams, avg_against_good_teams, total_games_played

import pandas as pd
import matplotlib.pyplot as plt

rows = []

def comparison(fpts_against_bad_teams, fpts_against_good_teams):
    diff = round(fpts_against_bad_teams - fpts_against_good_teams,2)
    percent_diff = (diff/round(fpts_against_good_teams, 2))*100 if fpts_against_good_teams != 0 else 0
    if fpts_against_bad_teams > fpts_against_good_teams:
        msg = f"Plays better against teams below 500. Bad: {fpts_against_bad_teams} vs Good: {fpts_against_good_teams}.  Diff (bad-good): {diff}"
    elif fpts_against_bad_teams < fpts_against_good_teams:
        msg = f"Plays better against teams above 500. Good: {fpts_against_good_teams} vs Bad: {fpts_against_bad_teams}.  Diff (bad-good): {diff}"
    else:
        msg = f"No difference in production against teams below v above 500."
    return msg, diff, percent_diff

def data_collection(name, player_id):
    player_avg_bad_teams, player_avg_good_teams, total_games_played = avg_fpts(player_id)
    msg, diff, percent_diff = comparison(player_avg_bad_teams, player_avg_good_teams)
    print(f"{name} results: {msg}. GP: {total_games_played}")
    rows.append({
        "player": name,
        "diff": diff,
        "percent_diff": percent_diff
    })

data_collection("Scottie", 4433134)

data_collection("Jamal Murray", 3936299)

data_collection("Yaxel", 5175737)

data_collection("Harper", 5037871)

data_collection("VJ", 5124612)

data_collection("McDaniels", 4431671)

data_collection("Cam Boozer", 5041935)

data_collection("Sharpe", 4432194)

data_collection("Edwards", 4594268)

data_collection("Ingram", 3913176)

data_collection("Moussa", 4433249)

data_collection("Ayo", 4397002)

data_collection("Castle", 4845367)

data_collection("Cam Spencer", 4433083)

data_collection("Brunson", 3934672)

data_collection("Duren", 4433621)

data_collection("Ty Jerome", 4065733)

data_collection("Maxey", 4431678)

data_collection("Wemby", 5104157)

data_collection("Franz Wagner", 4566434)

data_collection("Cade", 4432166)

df = pd.DataFrame(rows).sort_values("percent_diff")
print(df)

ax = df.plot(kind="barh", x="player", y="percent_diff", legend = False, figsize=(9,6))
ax.axvline(0, color="black", linewidth=1)
ax.set_xlabel("FPTS Production Increase Against Bad Teams")
ax.set_title("Fantasy Point Production Variation Against Bad Teams. Baseline: Good Teams.")
plt.tight_layout()
plt.show()

#from the data it looks like Twolves players have increased production against GOOD teams. So is it team based or player based? Such as play-off risers. That is player independent (Risers ex: Brunson) (Slumpers ex: Duren). Also can this relationship be used to determine if a player will be a playoff riser or slumper?
#next steps: 1) save data? in db or json? 2) stats/hypothesis test... 3) use results from 3 to build prediction model/assistant... + ML ?


