from random import randint
from random import choice

exits_coordinates={"north":(-3,0),
                   "south":(3,0),
                   "east":(0,3),
                   "west":(0,-3)
                   }

exits_opposites={"north":"south",
                 "south":"north",
                 "east":"west",
                 "west":"east"
                 }

class Room:
    def __init__(self):
        self.grid=[[' ' for i in range(7)] for j in range(7)]
        self.exit=[]
        
    def walls_gen(self):
        for i in range(1,6):
            self.grid[0][i]="═"
            self.grid[6][i]="═"
            self.grid[i][0]="║"
            self.grid[i][6]="║"
        self.grid[0][0]="╔"
        self.grid[0][6]="╗"
        self.grid[6][0]="╚"
        self.grid[6][6]="╝"
    
    def exits_gen(self,loc):
        if loc not in self.exit:
            self.exit.append(loc)
            y,x=exits_coordinates[loc]
            self.grid[3+y][3+x]="▧"
            
        
    def get_object(self,x,y):
        return self.grid[3+y][3+x]
    
    def get_position(self,x,y):
        return (3+x,3+y)
        
    def is_walkable(self,x,y):
        if x not in range(-3,4) or y not in range(-3,4):
            return False
        return self.get_object(x,y) in [" ","▧","▼","^","k","P","K"]
    
class Floor:
    def __init__(self):
        self.number=int()
        self.chests=int()
        self.locked_doors=int()
        self.spikes=int()
        self.rooms={(0,0):Room()}
        self.rooms[0,0].walls_gen()
        self.visited=[(0,0)]
        self.connect={}
        self.stairs_room=(0,0)
        
    def room_gen(self):
        room_num=min(randint(2,6)+self.number,8)
        while len(self.rooms) < room_num:
            co=choice(list(self.rooms.keys()))
            exitco=choice(list(exits_coordinates.keys()))
            x,y = exits_coordinates[exitco]
            nextco=(co[0]+x,co[1]+y)
            if nextco not in self.rooms:
                self.rooms[nextco]=Room()
                self.rooms[nextco].walls_gen()
                self.rooms[co].exits_gen(exitco)
                self.rooms[nextco].exits_gen(exits_opposites[exitco])
                if co not in self.connect:
                    self.connect[co] = {}
                if nextco not in self.connect:
                    self.connect[nextco] = {}
                self.connect[co][exitco] = nextco
                self.connect[nextco][exits_opposites[exitco]] = co
            
    def map_gen(self,room_pos):                                            
        minx=min(loc[1] for loc in self.rooms)
        miny=min(loc[0] for loc in self.rooms)
        maxx=max(loc[1] for loc in self.rooms)
        maxy=max(loc[0] for loc in self.rooms)
        W=(maxx-minx)//3+1
        H=(maxy-miny)//3+1
        map_grid = [['   ' for i in range(W*2+1)] for j in range(H*2+1)]
        for y,x in self.rooms:
            if (y,x)==room_pos:
                map_grid[(y-miny)//3*2+1][(x-minx)//3*2+1]='[$]'
            elif (y,x)==self.stairs_room and (y,x) in self.visited:
                map_grid[(y-miny)//3*2+1][(x-minx)//3*2+1]='[▼]'
            elif (y,x) in self.visited:
                map_grid[(y-miny)//3*2+1][(x-minx)//3*2+1]='[R]'
            else:
                for other in self.connect[(y,x)].values():
                    if other in self.visited:
                        map_grid[(y-miny)//3*2+1][(x-minx)//3*2+1]='[?]'
        for rooms in self.connect:
            if rooms not in self.visited:
                continue
            y,x = rooms
            for room_location in self.connect[rooms]:
                if room_location=="north":
                    map_grid[(y-miny)//3*2][(x-minx)//3*2+1]=' | '
                elif room_location=="south":
                    map_grid[(y-miny)//3*2+2][(x-minx)//3*2+1]=' | '
                elif room_location=="east":
                    map_grid[(y-miny)//3*2+1][(x-minx)//3*2+2]='---'
                elif room_location=="west":
                    map_grid[(y-miny)//3*2+1][(x-minx)//3*2]='---'
        for i in range(len(map_grid)):
            print(" "*50+' '.join(map_grid[i]))

    def stairs_gen(self):
        co=choice([loc for loc in self.rooms if loc!=(0,0)])
        self.rooms[co].grid[3][3]='▼'
        
    def spikes_gen(self):
        for co in self.rooms:
            if co!=(0,0):
                for i in range(randint(1,3)+self.number//2):
                    y=choice([1,2,4,5])
                    x=choice([1,2,4,5])
                    self.rooms[co].grid[y][x]='^'
                    
    def lock_gen(self):
        for co in self.rooms:
            if self.rooms[co].grid[3][3]=='▼':
                self.stairs_room=co
        for direction in self.connect[self.stairs_room]:
            y,x=exits_coordinates[direction]
            self.rooms[self.stairs_room].grid[3+y][3+x]='L'
            other=self.connect[self.stairs_room][direction]
            y,x=exits_coordinates[exits_opposites[direction]]
            self.rooms[other].grid[3+y][3+x]='L'

    def items_gen(self):
        rooms=[co for co in self.rooms if co!=self.stairs_room]
        self.rooms[(0,0)].grid[1][1]='k'
        self.rooms[choice(rooms)].grid[5][5]='P'
        self.rooms[choice(rooms)].grid[1][5]='K'
        
    def monsters_gen(self):
        for co in self.rooms:
            if co!=(0,0) and randint(0,3)<1+self.number//2:
                y=choice([1,5])
                x=choice([1,2,4,5])
                if self.rooms[co].grid[y][x]==' ':
                    self.rooms[co].grid[y][x]='M'

    def unlock(self):
        for room in self.rooms.values():
            for y in range(7):
                for x in range(7):
                    if room.grid[y][x]=='L':
                        room.grid[y][x]='▧'
                        
    def to_data(self):
        rooms=[]
        for co in self.rooms:
            rooms.append({"pos":co,"grid":self.rooms[co].grid,"exit":self.rooms[co].exit})
        return {"number":self.number,
                "rooms":rooms,
                "stairs_room":self.stairs_room,
                "visited":self.visited
                }

    def from_data(self,data):
        self.number=data["number"]
        self.stairs_room=tuple(data["stairs_room"])
        self.visited=[tuple(co) for co in data["visited"]]
        self.rooms={}
        self.connect={}
        for room_data in data["rooms"]:
            co=tuple(room_data["pos"])
            room=Room()
            room.grid=room_data["grid"]
            room.exit=room_data["exit"]
            self.rooms[co]=room
            self.connect[co]={}
            for direction in room.exit:
                y,x=exits_coordinates[direction]
                self.connect[co][direction]=(co[0]+y,co[1]+x)
    