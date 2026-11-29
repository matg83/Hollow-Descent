import os
import json
from .score import save_in, load_from
from .dungeon import Room, Floor

colors={'▼':'\033[36m▼\033[0m',
        'L':'\033[33m▧\033[0m',
        'k':'\033[33mk\033[0m',
        'P':'\033[35m■\033[0m',
        'K':'\033[35m■\033[0m',
        'M':'\033[32mM\033[0m'
        }

def clearcmd():
    os.system("cls" if os.name == "nt" else "clear")

class Player:
    
    def __init__(self,name):
        self.profile=None
        self.name=name
        self.health=5
        self.message=""
        self.x=0
        self.y=0
        self.current_floor=0
        self.current_room=Room()
        self.floor=None
        self.room_pos=(0,0)
        self.inventory=[]
        self.moves=0
        self.is_holding=False
        self.is_alive=True
        self.score=0
        
    def display_player(self):
        for y in range(7):
            line=[]
            for x in range(7):
                if (x,y)==(self.x+3,self.y+3):
                    line.append('\033[31m♥\033[0m')
                elif self.current_room.grid[y][x] in colors:
                    line.append(colors[self.current_room.grid[y][x]])
                else:
                    line.append(self.current_room.grid[y][x])
            if y==0 or y==6:
                print(" "*52+'═'.join(line))
            else:
                print(" "*52+' '.join(line))
        
    def grid_position(self):
        return (self.y+3,self.x+3)
        
    def move_player(self,x,y):
        self.moves+=1
        if self.x+x not in range(-3,4) or self.y+y not in range(-3,4):
            self.change_room(x,y)
        elif self.current_room.get_object(self.x+x,self.y+y)=='L':
            if "key" in self.inventory:
                self.inventory.remove("key")
                self.floor.unlock()
                self.message="La porte s'ouvre !"
            else:
                self.message="La porte est fermée, il faut une clé"
        elif self.current_room.is_walkable(self.x+x,self.y+y):
            self.x+=x
            self.y+=y
            case=self.current_room.get_object(self.x,self.y)
            if case=='▼':
                self.descend()
            elif case=='^':
                self.damage()
                self.message="Aïe, un pic ! (-1 PV)"
            elif case=='k':
                self.inventory.append("key")
                self.current_room.grid[self.y+3][self.x+3]=' '
                self.message="Vous ramassez une clé"
            elif case=='K':
                self.inventory.append("key")
                self.current_room.grid[self.y+3][self.x+3]=' '
                self.message="Le coffre contient une clé"
            elif case=='P':
                if self.health<5:
                    self.health+=1
                self.current_room.grid[self.y+3][self.x+3]=' '
                self.message="Le coffre contient une potion (+1 PV)"
                
    def monsters_move(self):
        grid=self.current_room.grid
        monsters=[]
        for y in range(1,6):
            for x in range(1,6):
                if grid[y][x]=='M':
                    monsters.append((y,x))
        py=self.y+3
        px=self.x+3
        for y,x in monsters:
            new_y=y
            new_x=x
            if abs(py-y)>abs(px-x):
                if py>y:
                    new_y=y+1
                else:
                    new_y=y-1
            else:
                if px>x:
                    new_x=x+1
                else:
                    new_x=x-1
            if (new_y,new_x)==(py,px):
                self.damage()
                self.message="Un monstre vous attaque ! (-1 PV)"
            elif grid[new_y][new_x]==' ' and (new_y,new_x) not in [(3,1),(3,5),(1,3),(5,3)]:
                grid[y][x]=' '
                grid[new_y][new_x]='M'

    def change_room(self,x,y):
        self.room_pos=(self.room_pos[0]+y*3,self.room_pos[1]+x*3)
        self.current_room=self.floor.rooms[self.room_pos]
        self.x=-self.x
        self.y=-self.y
        if self.room_pos not in self.floor.visited:
            self.floor.visited.append(self.room_pos)


    def damage(self):
        self.health-=1
        if self.health<=0:
            self.is_alive=False
        
    def name_change(self):
        clearcmd()
        new_name = str(input(f"Are you sure to change your username {self.name} ? (y/n)"))
        clearcmd()
        if new_name.lower() == "y":
            new_name = str(input("Choose a new username (up to 8 characters):"))
            while len(new_name)>8 or new_name == "":
                clearcmd()
                new_name = str(input("Invalid username, retry"))
            clearcmd()
            self.name=new_name
            input(f"Username changed to {self.name}, press any key to continue")
            clearcmd()
        else:
            input("Username remains the same, press any key to continue")
            clearcmd()
            
    def new_floor(self):
        self.floor=Floor()
        self.floor.number=self.current_floor
        self.floor.room_gen()
        self.floor.stairs_gen()
        self.floor.spikes_gen()
        self.floor.lock_gen()
        self.floor.items_gen()
        self.floor.monsters_gen()
        self.room_pos=(0,0)
        self.current_room=self.floor.rooms[(0,0)]
        self.x=0
        self.y=0

    def descend(self):
        bonus=max(0,10*len(self.floor.rooms)-self.moves)
        self.score+=100*(self.current_floor+1)+bonus
        self.current_floor+=1
        self.moves=0
        self.message=f"Étage {self.current_floor} ! Bonus de rapidité : +{bonus}"
        self.new_floor()

    def save(self):
        data={"name":self.name,
              "health":self.health,
              "score":self.score,
              "current_floor":self.current_floor,
              "is_alive":self.is_alive,
              "moves":self.moves,
              "room_pos":self.room_pos,
              "x":self.x,
              "y":self.y
              }
        save_in("saves/save.json",self.profile,data)
        save_in("data/inventory.json",self.profile,self.inventory)
        save_in("saves/floor.json",self.profile,self.floor.to_data())

    def load(self):
        data=load_from("saves/save.json",self.profile)
        self.health=data["health"]
        self.score=data["score"]
        self.current_floor=data["current_floor"]
        self.moves=data["moves"]
        self.room_pos=tuple(data["room_pos"])
        self.x=data["x"]
        self.y=data["y"]
        self.inventory=load_from("data/inventory.json",self.profile)
        self.floor=Floor()
        self.floor.from_data(load_from("saves/floor.json",self.profile))
        self.current_room=self.floor.rooms[self.room_pos]