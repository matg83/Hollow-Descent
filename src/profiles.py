import json
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def load_profiles():
    with open("data/profiles.json") as file:
        return json.load(file)

def save_profiles(profiles):
    with open("data/profiles.json","w") as file:
        json.dump(profiles,file,indent=4)
        
def create_profile(login,password):
    profiles=load_profiles()
    if login in profiles:
        return False
    profiles[login]={"name":login,"password":hash_password(password)}
    save_profiles(profiles)
    return True

def change_password(login,password):
    profiles=load_profiles()
    profiles[login]["password"]=hash_password(password)
    save_profiles(profiles)

def delete_profile(login):
    for path in ["data/profiles.json","saves/save.json","saves/floor.json","data/inventory.json"]:
        with open(path) as file:
            data=json.load(file)
        if login in data:
            del data[login]
        with open(path,"w") as file:
            json.dump(data,file)

def check_login(login,password):
    profiles=load_profiles()
    return login in profiles and profiles[login]["password"]==hash_password(password)

def get_name(login):
    return load_profiles()[login]["name"]

def set_name(login,name):
    profiles=load_profiles()
    profiles[login]["name"]=name
    save_profiles(profiles)