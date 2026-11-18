points = {}

with open("bundesliga.txt", "r") as file:
    # print(file.read())
    for line in file:
        # line = line.strip()
        # if line == "": # skip empty lines
        #     continue

        home_away, away_team, home_team_goal, away_team_goal = line.split(";")
        home_team_goal = int(home_team_goal)
        away_team_goal = int(away_team_goal)

        if home_away not in points:
            points[home_away] = 0
        if away_team not in points:
            points[away_team] = 0

        if home_team_goal > away_team_goal:
            points[home_away] += 3
        elif home_team_goal < away_team_goal:
            points[away_team] += 3
        else:
            points[home_away] += 1
            points[away_team] += 1

print("(a):")
print(points, "\n")

points_table = sorted(points.items(), key=lambda item: item[1], reverse=True)
print("(b): ")
print(points_table, "\n")

print("(c): ")
rank = 1
print("Pl.", "Team", " " * 20  , "P")
for rank, (team, point) in enumerate(points_table, start=1):
    print(f" {rank}. {team:<20} {point:>6}")
