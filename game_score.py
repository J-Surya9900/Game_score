player_name = input("Enter player name:")
games_played = int(input("Enter the number of games playes: "))
total_score = int(input("Enter the total score: "))

average_score = total_score / games_played


print(f"\nPlayer: {player_name}")
print(f"\nGames Played: {games_played}")
print(f"\nTotal Score: {total_score}")
print(f"\nAverage Score: {average_score}")