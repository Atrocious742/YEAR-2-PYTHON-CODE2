import random 
import csv 
with open ('05 - Bracket - Teams.csv', 'r') as file:
    reader = csv.reader(file)
    for row in reader:
        pass

def sign_up():
    team_name = input("enter your team name")
    team_tag = input("enter your team tag (3 letters): ")
    player1 = input("enter a player name: ")
    player2 = input("enter another player name: ")
    player3 = input("enter the last  player name: ")

    players = f"players entered are", player1, player2, player3
    
    print(players)
    player_validation = input("are these the correct names of your players and team name? (yes/no): ")
    if player_validation == 'yes':
        pass 
    else: 
        print("please enter the correct player names, and team name")
        sign_up()

def ladder():
    print("welcome to the esports ladder")
    print("your first opponent will be randomly selected from the number of other teams of players")
    print("the winner of each match will be randomly selected, and the winner will move on to the next round")

sign_up()
ladder()