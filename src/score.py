import json
import os

def create_files():
    if not os.path.exists("saves/save.json"):
        with open("saves/save.json","w") as file:
            json.dump({},file)
    if not os.path.exists("data/scores.json"):
        with open("data/scores.json","w") as file:
            json.dump([],file)
    if not os.path.exists("data/inventory.json"):
        with open("data/inventory.json","w") as file:
            json.dump({},file)
    if not os.path.exists("data/profiles.json"):
        with open("data/profiles.json","w") as file:
            json.dump({},file)
    if not os.path.exists("saves/floor.json"):
        with open("saves/floor.json","w") as file:
            json.dump({},file)
            
def save_in(path,profile,value):
    with open(path) as file:
        data=json.load(file)
    data[profile]=value
    with open(path,"w") as file:
        json.dump(data,file)

def load_from(path,profile):
    with open(path) as file:
        return json.load(file)[profile]
    
def can_continue(profile):
    with open("saves/save.json") as file:
        saves=json.load(file)
    return profile in saves and saves[profile]["is_alive"]
    
def load_scores():
    with open("data/scores.json") as file:
        return json.load(file)
    
def add_score(player):
    scores=load_scores()
    scores.append([player.score,player.name,player.current_floor,player.profile])
    scores.sort(reverse=True)
    with open("data/scores.json","w") as file:
        json.dump(scores[:10],file)