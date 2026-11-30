import os
from getpass import getpass
from pynput import keyboard
from queue import Queue
from src.profiles import create_profile, check_login, get_name, set_name, change_password, delete_profile
from src.player import Player
from src.dungeon import Floor
from src.score import create_files, can_continue, load_scores, add_score

title=r"""   o         o                 o    o                                                                                 
 <|>       <|>               <|>  <|>                                                                                
 < >       < >               / \  / \                                                                                
  |         |     o__ __o    \o/  \o/    o__ __o     o              o                                                
  o__/_ _\__o    /v     v\    |    |    /v     v\   <|>            <|>                                               
  |         |   />       <\  / \  / \  />       <\  < >            < >                                               
 <o>       <o>  \         /  \o/  \o/  \         /   \o    o/\o    o/                                                
  |         |    o       o    |    |    o       o     v\  /v  v\  /v                                                 
 / \       / \   <\__ __/>   / \  / \   <\__ __/>      <\/>    <\/>                                                  
                                                                                                                     
                                                                                                                     
                                                                                                                     
              o__ __o        o__ __o__/_   o__ __o          o__ __o     o__ __o__/_   o          o   ____o__ __o____ 
             <|     v\      <|    v       /v     v\        /v     v\   <|    v       <|\        <|>   /   \   /   \  
             / \     <\     < >          />       <\      />       <\  < >           / \\o      / \        \o/       
             \o/       \o    |          _\o____         o/              |            \o/ v\     \o/         |        
              |         |>   o__/_           \_\__o__  <|               o__/_         |   <\     |         < >       
             / \       //    |                     \    \\              |            / \    \o  / \         |        
             \o/      /     <o>          \         /      \         /  <o>           \o/     v\ \o/         o        
              |      o       |            o       o        o       o    |             |       <\ |         <|        
             / \  __/>      / \  _\o__/_  <\__ __/>        <\__ __/>   / \  _\o__/_  / \        < \        / \       
    """

key_queue=Queue()

def on_press(key):
    try:
        key_queue.put(key.char.lower())
    except AttributeError:
        pass

create_files()

moves = {"z": (0, -1),
         "s": (0, 1),
         "q": (-1, 0),
         "d": (1, 0)
         }

profile=None
listener=keyboard.Listener(on_press=on_press)
listener.start()
while profile is None:
    os.system("cls" if os.name == "nt" else "clear")
    print(title)
    print(" "*50+"1. Se connecter")
    print(" "*50+"2. Créer un profil")
    print(" "*50+"3. Quitter")
    choice=input(" "*50+"Choix : ")
    if choice=="3":
        exit()
    if choice!="1" and choice!="2":
        continue
    login=input(" "*50+"Identifiant : ")
    password=getpass(" "*50+"Mot de passe : ")
    if login=="" or password=="":
        continue
    if choice=="1":
        if check_login(login,password):
            profile=login
        else:
            input(" "*50+"Identifiant ou mot de passe incorrect")
    elif choice=="2":
        if create_profile(login,password):
            profile=login
        else:
            input(" "*50+"Ce profil existe déjà")

name=get_name(profile)
medals=['\033[33m','\033[37m','\033[38;5;130m']

while True:
    os.system("cls" if os.name == "nt" else "clear")
    print(title)
    print(" "*50+"Joueur : "+name)
    print()
    print(" "*50+"1. Nouvelle partie")
    print(" "*50+"2. Continuer")
    print(" "*50+"3. Scores")
    print(" "*50+"4. Changer de nom")
    print(" "*50+"5. Changer de mot de passe")
    print(" "*50+"6. Supprimer le profil")
    print(" "*50+"7. Quitter")
    choice=input(" "*50+"Choix : ")
    if choice=="1" or choice=="2":
        player=Player(name)
        player.profile=profile
        if choice=="1":
            player.new_floor()
        else:
            if not can_continue(profile):
                input(" "*50+"Aucune partie en cours")
                continue
            player.load()
        player.save()
        while player.is_alive:
            os.system("cls" if os.name == "nt" else "clear")
            print(" "*40+f"Étage {player.current_floor} | Score {player.score} | PV {player.health}")
            print(" "*40+f"Clés : \033[33m{player.inventory.count('key')}\033[0m | Pas : {player.moves}")
            print()
            player.display_player()
            print()
            player.floor.map_gen(player.room_pos)
            print()
            print(" "*45+player.message)
            player.message=""
            print(" "*45+"ZQSD pour bouger, X pour le menu")
            key=key_queue.get()
            if key=="x":
                break
            if key in moves:
                player.move_player(*moves[key])
                if player.is_alive and player.moves%2==0:
                    player.monsters_move()
                player.save()
        if not player.is_alive:
            add_score(player)
            input(" "*45+f"GAME OVER | Score {player.score}")
    elif choice=="3":
        os.system("cls" if os.name == "nt" else "clear")
        print(" "*50+"MEILLEURS SCORES")
        print()
        scores=load_scores()
        for i in range(len(scores)):
            s=scores[i]
            line=f"{i+1}. {s[1]} : {s[0]} pts (étage {s[2]})"
            if len(s)>3 and s[3]==profile:
                line=line+" <- vous"
            if i<3:
                line=medals[i]+line+'\033[0m'
            print(" "*45+line)
        input()
    elif choice=="4":
        player=Player(name)
        player.name_change()
        name=player.name
        set_name(profile,name)
    elif choice=="5":
        old=getpass(" "*50+"Ancien mot de passe : ")
        if check_login(profile,old):
            new=getpass(" "*50+"Nouveau mot de passe : ")
            if new!="":
                change_password(profile,new)
                input(" "*50+"Mot de passe changé")
        else:
            input(" "*50+"Mot de passe incorrect")
    elif choice=="6":
        sure=input(" "*50+"Supprimer le profil ? (y/n) : ").lower()
        if sure=="y":
            password=getpass(" "*50+"Mot de passe : ")
            if check_login(profile,password):
                delete_profile(profile)
                input(" "*50+"Profil supprimé")
                exit()
            else:
                input(" "*50+"Mot de passe incorrect")
    elif choice=="7":
        break
listener.stop()