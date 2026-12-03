import pyxel
import json
import time
import random

pyxel.init(width=320, height=208, title="Earth Evolution        tapez [e] en jeu pour ouvrir le menu des bâtiments")
pyxel.mouse(False)
pyxel.load("../Data/DATA.PYXRES")

class Building:
    def __init__(self, name, cost, prod, co, biome, woodC=0, metalC=0, waterC=0, techC=0, foodC=0, woodP=0, metalP=0, waterP=0, techP=0, foodP=0, naitP=0, mortP=0, CO2P=0, timeMultS=0):
        self.name = name
        self.cost = cost
        self.prod = prod
        self.coX = co[0]
        self.coY = co[1]
        self.biome = biome
        self.wood = woodC
        self.metal = metalC
        self.water = waterC
        self.tech = techC
        self.food = foodC
        self.woodP = woodP
        self.metalP = metalP
        self.waterP = waterP
        self.techP = techP
        self.foodP = foodP
        self.naitP = naitP
        self.mortP = mortP
        self.CO2P = CO2P
        self.timeMultS = timeMultS

class Evolution:
    def __init__(self, name, upsides, downsides, woodPB=0, metalPB=0, waterPB=0, techPB=0, foodPB=0, woodCs=0, metalCs=0, waterCs=0, techCs=0, foodCs=0, CO2PB=0, CO2Cs=0, popPB=0, popCs=0):
        self.name = name
        self.upsides = upsides
        self.downsides = downsides
        self.woodPB = woodPB
        self.metalPB = metalPB
        self.waterPB = waterPB
        self.techPB = techPB
        self.foodPB = foodPB
        self.CO2PB = CO2PB
        self.woodCs = woodCs
        self.metalCs = metalCs
        self.waterCs = waterCs
        self.techCs = techCs
        self.foodCs = foodCs
        self.CO2Cs = CO2Cs
        self.popPB = popPB
        self.popCs = popCs

House0 = Building("Maison Level 1", "50 wood, 75 food", "2 humain/an", [64,16], [[32,32], [96,32]], woodC=50, foodC=75, naitP=2, CO2P=0.01)
House1 = Building("Maison Level 2", "100 wood, 150 food", "5 humain/an",[64,0], [[32,32], [96,32]], woodC=100, foodC=150, naitP=5, CO2P=0.2)
Farm0 = Building("Ferme Level 1", "75 wood", "2 nourriture/an", [16,16], [[48,32]], woodC=75, foodP=2, CO2P=0.01)
Farm1 = Building("Ferme Level 2", "150 wood, 100 tech", "5 nourriture/an", [16,0], [[48,32]], woodC=150, techC=100, foodP=5, CO2P=0.02)
Factory0 = Building("Usine Level 1", "100 metal, 50 food", "2 tech/an", [32,16], [[32,32], [96,32]], metalC=100, foodC=50, techP=2, CO2P=0.01)
Factory1 = Building("Usine Level 2", "200 metal, 100 food", "5 tech/an", [32,0], [[32,32], [96,32]], metalC=200, foodC=100, techC=100, techP=5, CO2P=0.2)
Lab0 = Building("Recherches Level 1", "125 wood, 125 metal, 125 water, 125 tech, 125 food", "+ vitesse du jeu", [48,16], [[32,32], [96,32]], woodC=125, metalC=125, waterC=125, techC=125, foodC=125, CO2P=0.02, timeMultS=0.05)
Lab1 = Building("Recherches Level 2", "250 wood, 250 metal, 250 water, 250 tech, 250 food", "++ vitesse du jeu", [48,0], [[32,32], [96,32]], woodC=250, metalC=250, waterC=250, techC=250, foodC=250, CO2P=0.05, timeMultS=0.1)
Mine0 = Building("Mine Level 1", "25 wood, 25 food, 75 tech", "2 metal/an", [80,16], [[64,32]], woodC=25, foodC=25, techC=75, metalP=2, CO2P=0.02)
Mine1 = Building("Mine Level 2", "50 wood, 50 food, 150 tech", "5 metal/an", [80,0], [[64,32]], woodC=50, foodC=50, techC=150, metalP=5, CO2P=0.05)
Well0 = Building("Puit Level 1", "10 wood, 20 food", "2 eau/an", [96,16], [[16,32]], woodC=10, foodC=20, waterP=2, CO2P=0.02)
Well1 = Building("Puit Level 2", "10 wood, 20 food, 100 tech", "5 eau/an", [96,0], [[0,32]], woodC=10, foodC=20, techC=100, waterP=5, CO2P=0.05)
Saw0 = Building("Scierie Level 1", "25 wood, 75 metal, 25 food", "2 bois/an", [112,16], [[80,32]], woodC=25, metalC=75, foodC=25, woodP=2, CO2P=0.02)
Saw1 = Building("Scierie Level 2", "50 wood, 150 metal, 50 food, 100 tech", "5 bois/an", [112,0], [[80,32]], woodC=50, metalC=150, foodC=50, techC=100, woodP=5, CO2P=0.05)

Buildings = [House0, House1, Farm0, Farm1, Factory0, Factory1, Lab0, Lab1, Mine0, Mine1, Well0, Well1, Saw0, Saw1]

Savon = Evolution("Savon", "+2 humain/an", "-2 nourriture/an", popPB=2, foodCs=1)
Tissu = Evolution("Tissu", "+2 humain/an", "-2 bois/an", popPB=2, woodCs=1)

Charrue = Evolution("Charrue", "+2 nourriture/an", "-3 bois/an", foodPB=2, woodCs=3)
Scie = Evolution("Scie", "+2 bois/an", "-3 metal/an", woodPB=2, metalCs=3)

Poterie = Evolution("Poterie", "+2 eau/an", "-3 tech/an", waterPB=2, techCs=3)
Armurerie = Evolution("Armurerie", "+2 humain/an", "-3 metal/an", popPB=2, metalCs=3)

FoursMetallurgiques = Evolution("Fours Metallurgiques", "+2 tech/an", "-3 metal/an", techPB=2, metalCs=3)
Mines = Evolution("Mines d'Argent", "+2 metal/an", "-5 humain/an", metalPB=2, popCs=5)

Forge = Evolution("Forge", "+2 tech/an", "+0.02 ppm/an", techPB=2, CO2PB=0.02)
Alliage = Evolution("Alliage", "+2 metal/an", "-4 tech/an", metalPB=2, techCs=4)

ChateauPierre = Evolution("Chateau de Pierre", "+5 humain/an", "-4 metal/an", popPB=5, metalCs=4)
ChateauBois = Evolution("Chateau de Bois", "+5 humain/an", "-4 bois/an", popPB=5, woodCs=4)

PoudreCanon = Evolution("Poudre a Canon", "+2 tech/an", "+0.03 ppm/an", techPB=2, CO2PB=0.03)
Deforestation = Evolution("Deforestation", "+2 bois/an", "+0.03 ppm/an", woodPB=2, CO2PB=0.03)

Distillerie = Evolution("Distillerie", "+2 nourriture/an", "-6 humain/an", foodPB=2, popCs=6)
Monoculture = Evolution("Monoculture", "+2 nourriture/an", "+0.03 ppm/an", foodPB=2, CO2PB=0.03)

MachineVapeur = Evolution("Machine a Vapeur", "+5 humain/an", "+0.1 ppm/an", popPB=5, CO2PB=0.1)
EnergieEolienne = Evolution("Energie Eolienne", "-0.05 ppm/an", "-6 eau/an", CO2PB=-0.05, waterCs=6)

Train = Evolution("Train a Vapeur", "+5 humain/an", "+0.05 ppm/an", popPB=5, CO2PB=0.05)
Caleche = Evolution("Caleche", "-0.03 ppm/an", "-5 humain/an", CO2PB=-0.03, popCs=5)

Usines = Evolution("Greniers Seigneuriaux", "+10 tech/an", "+0.1 ppm/an", techPB=10, CO2PB=0.1)
Artisanat = Evolution("Celliers Familiaux", "+5 tech/an", "+0.05 ppm/an", techPB=5, CO2PB=0.05)

Canal = Evolution("Canal", "+5 eau/an", "-6 nourriture/an", waterPB=5, foodCs=6)
Pompe = Evolution("Pompe", "+10 eau/an", "+0.06 ppm/an", waterPB=10, CO2PB=0.06)

Permaculture = Evolution("Permaculture", "+3 nourriture/an", "-6 bois/an", foodPB=3, woodCs=6)
OrGeMo = Evolution("OGM", "+6 nourriture/an", "+0.08 ppm/an", foodPB=6, CO2PB=0.08)

MoteurElectrique = Evolution("Moteur Electrique", "+2 tech/an", "-5 metal/an", techPB=2, metalCs=5)
MoteurThermique = Evolution("Moteur Thermique", "+2 tech/an", "+0.05 ppm/an", techPB=2, CO2PB=0.05)

Explosifs = Evolution("Explosifs", "+2 metal/an", "+0.05 ppm/an", metalPB=2, CO2PB=0.05)
Tronconneuse = Evolution("Tronconneuse", "+2 bois/an", "+0.05 ppm/an", woodPB=2, CO2PB=0.05)

CentraleCharbon = Evolution("Centrale a Charbon", "+2 tech/an", "+0.1 ppm/an", techPB=2, CO2PB=0.1)
CentraleNucleaire = Evolution("Centrale Nucleaire", "+2 tech/an", "-6 eau/an", techPB=2, waterCs=6)

SuperCalculateur = Evolution("Super Calculateur", "+3 tech/an", "+0.05 ppm/an", techPB=3, CO2PB=0.05)
Automates = Evolution("Automates", "+3 tech/an", "-6 humain/an", techPB=3, popCs=6)

FourGaz = Evolution("Fours a Gaz", "+3 nourriture/an", "+0.05 ppm/an", foodPB=3, CO2PB=0.05)
FourElectrique = Evolution("Fours Electriques", "+3 nourriture/an", "-6 tech/an", foodPB=3, techCs=6)

ExploitationSpatiale = Evolution("Exploitation Spatiale", "+3 metal/an", "-6 humain/an", metalPB=3, popCs=6)
Excavateurs = Evolution("Excavateurs", "+3 metal/an", "+0.09 ppm/an", metalPB=3, CO2PB=0.09)

Metropole = Evolution("Metropole", "+10 humain/an", "+0.2 ppm/an", popPB=10, CO2PB=0.2)
Village = Evolution("Village", "-0.1 ppm/an", "-2 humain/an", CO2PB=-0.1, popCs=2)

Evolution_Pairs = {
    "Hygiene":[Savon, Tissu],
    "Agriculture":[Charrue, Scie],
    "Technologie":[Poterie, Armurerie],
    "Technique":[FoursMetallurgiques, Mines],
    "Metal":[Forge, Alliage],
    "Architecture":[ChateauPierre, ChateauBois],
    "Production":[PoudreCanon, Deforestation],
    "Nourriture":[Distillerie, Monoculture],
    "Energie":[MachineVapeur, EnergieEolienne],
    "Transport":[Train, Caleche],
    "Usines":[Usines, Artisanat],
    "Eau":[Canal, Pompe],
    "Ecologie":[Permaculture, OrGeMo],
    "Moteurs":[MoteurElectrique, MoteurThermique],
    "Outils":[Explosifs, Tronconneuse],
    "Centrales":[CentraleCharbon, CentraleNucleaire],
    "Informatique":[SuperCalculateur, Automates],
    "Four":[FourGaz, FourElectrique],
    "Excavation":[ExploitationSpatiale, Excavateurs],
    "Urbanisation":[Metropole, Village]
}

Biomes_id = {
    (0,32):"Etendue d'eau",
    (16,32):"Sable",
    (32,32):"Plaine",
    (48,32):"Terre cultivable",
    (64,32):"Gisement",
    (96,32):"Roche",
    (80,32):"Foret"
}

menubat = {
    282:{2:(16,48), 22:House0, 42:Farm0, 62:Factory0, 82:Lab0, 102:Mine0, 122:Well0, 142:Saw0},
    302:{2:(32,48), 22:House1, 42:Farm1, 62:Factory1, 82:Lab1, 102:Mine1, 122:Well1, 142:Saw1}
}

Matches = {
    (0,0) : None,
    (16,48) : "MouseDestroy",
    (32,48) : "MouseGrab",
    (16,16) : Farm0.name,
    (16,0) : Farm1.name,
    (32,16) : Factory0.name,
    (32,0) : Factory1.name,
    (48,16) : Lab0.name,
    (48,0) : Lab1.name,
    (64,16) : House0.name,
    (64,0) : House1.name,
    (80,16) : Mine0.name,
    (80,0) : Mine1.name,
    (96,16) : Well0.name,
    (96,0) : Well1.name,
    (112,16) : Saw0.name,
    (112,0) : Saw1.name
}

MatchesInv = {}
for k, v in Matches.items():
    MatchesInv[v] = k

def update_sec():
    global last_sec_update, WorldData
    if (time.time() - last_sec_update) >= 1*float(WorldData["year_mult"]) and GameLayer == "Game":
        last_sec_update = time.time()
        WorldData["year"] = str(int(WorldData["year"]) + 1)
        for resource in WorldData["resources"]:
            WorldData["resources"][resource] = str(max(0, int(WorldData["resources"][resource]) + (int(WorldData["resource_production"][resource]) - int(WorldData["resource_Cs"][resource]))))
        WorldData["stats"]["people"] = str(max(0, int(WorldData["stats"]["people"]) + int(WorldData["stats"]["birth"]) - int(WorldData["stats"]["death"])  - int(round(float(WorldData["stats"]["CO2"]))/100)))
        WorldData["stats"]["CO2"] = str(round(float(WorldData["stats"]["CO2"]) + float(WorldData["stats"]["CO2evol"]), 2))

def set():
    global temp, GameMenuBat, hold, MainMenu, MainMenuLayer, cursor, FullScreen, MouseState, lastclic, last_sec_update, hover_menu, debug, last_event, endgame_test, endgame_show, endgame_anim_layer, eventpair, eventshowed, Pause, DescrB
    lastclic = time.time()
    last_sec_update = time.time()
    last_event = time.time()
    temp = None
    GameMenuBat = False
    hold = None
    MainMenu = True
    MainMenuLayer = "Main"
    cursor = [" "," "," "]
    FullScreen = False
    MouseState = "Base"
    hover_menu = False
    debug = False
    endgame_test = False
    endgame_show = False
    endgame_anim_layer = 1
    eventpair = None
    eventshowed = False
    Pause = False
    DescrB = None

def TaskBarMessageSet():
    global TaskBarMessageCountdown, TaskBarMessage
    if TaskBarMessage != None and TaskBarMessageCountdown == None:
        TaskBarMessageCountdown = time.time()
        pyxel.text(230, 200, TaskBarMessage, 13)
    if TaskBarMessage != None and TaskBarMessageCountdown != None:
        if (time.time() - TaskBarMessageCountdown) <= 1:
            pyxel.text(230, 200, TaskBarMessage, 13)
        else:
            TaskBarMessage = None
            TaskBarMessageCountdown = None

def TaskBarShow():
    global TaskBarMessage, Biome, hover_menu, couleur_ppm
    for _ in range(20):
        pyxel.blt(0 + (_ * 16), 192, 1, 0, 32, 16, 16, 0)
    if hover_menu == True:
        pyxel.blt(0, 192, 0, 0, 64, 16, 16, 0)
    else:
        pyxel.blt(0, 192, 0, 0, 64, 16, 16, 4)
    pyxel.text(230, 194, Biome, 6)
    pyxel.text(20, 194, "metal: " + str(WorldData["resources"]["metal"]), 7)
    pyxel.text(20, 200, "Bois: " + str(WorldData["resources"]["wood"]), 7)
    pyxel.text(90, 194, "Eau: " + str(WorldData["resources"]["water"]), 7)
    pyxel.text(90, 200, "Nourriture: " + str(WorldData["resources"]["food"]), 7)
    pyxel.text(160, 194, "Objets tech: " + str(WorldData["resources"]["tech_stuff"]), 7)
    pyxel.text(160, 200, "Population: " + str(WorldData["stats"]["people"]), 7)
    pyxel.rect(0, 186, 29, 6, 5)
    pyxel.rect(0, 187, 28, 5, 1)
    pyxel.text(0, 187, "An " + WorldData["year"], 7)
    if float(WorldData["stats"]["CO2"]) <= 400:
        couleur_ppm = 3
    elif float(WorldData["stats"]["CO2"]) <= 800:
        couleur_ppm = 9
    else: couleur_ppm = 8
    pyxel.rect(276, 186, 64, 6, couleur_ppm + 1)
    pyxel.rect(277, 187, 63, 5, couleur_ppm)
    pyxel.text(278, 187, WorldData["stats"]["CO2"] + " ppm", 7)
    TaskBarMessageSet()

def biomedetect():
    global Biome, GameLayer, GameMenuBat, map, Biomes_id
    if GameLayer == "Game":
        if 0 <= pyxel.mouse_y // 16 * 16 <= 176 and 0 <= pyxel.mouse_x //16 * 16 <= 304:
                Biome = Biomes_id[tuple(map[str((pyxel.mouse_y // 16 * 16))][str((pyxel.mouse_x // 16 * 16))])]
        else : Biome = " "
                
    else : Biome = "Menu"

def start():
    global start_time
    start_time = time.time()

def endgame_condition():
    global endgame_cause
    if int(WorldData["year"]) >= 2026:
        endgame()
        endgame_cause = "year"
    elif int(WorldData["stats"]["people"]) <= 0:
        endgame()
        endgame_cause = "people"

def endgame():
    global endgame_test, GameLayer, endgame_show, endgame_anim_layer, MainMenuLayer, MainMenu
    endgame_test = True
    endgame_show = True
    GameLayer = "Game"
    if pyxel.btnp(pyxel.KEY_SPACE) == True:
        endgame_anim_layer += 1
    if endgame_anim_layer == 4:
        MainMenu = True
        MainMenuLayer = "Main"

def endgame_anim():
    pyxel.rect(64, 48, 192, 96, 1)
    pyxel.rectb(64, 48, 192, 96, 5)

def Save(file):
    with open("../Data/Saves/EEsavefile" + file, "w") as savefile:
        json.dump(WorldData, savefile)

def Load(file):
    global WorldData
    with open("../Data/Saves/EEsavefile" + file, "r") as savefile:
        WorldData = json.load(savefile)

def LoadMap(mapfile):
    global WorldData
    with open("../Data/Maps/EEmapcustom" + mapfile, "r") as mf:
        WorldData["map"] = json.load(mf)

def reset(default):
    global WorldData
    WorldData = {
        "map":{},
        "year":"1",
        "year_mult":"1",
        "lastyearevent":"0",
        "stats":{
            "CO2":"250",
            "CO2evol":"0.01",
            "people":"10",
            "death":"1",
            "birth":"4"
            },
        "resources":{
            "metal":"100",
            "wood":"100",
            "food":"100",
            "water":"100",
            "tech_stuff":"100"
            },
        "resource_production":{
            "metal":"1",
            "wood":"1",
            "food":"1",
            "water":"1",
            "tech_stuff":"1"
            },
        "resource_Cs":{
            "metal":"0",
            "wood":"0",
            "food":"0",
            "water":"0",
            "tech_stuff":"0"
            },
        "buildings":{
            "Ferme Level 1":[],
            "Ferme Level 2":[],
            "Usine Level 1":[],
            "Usine Level 2":[],
            "Recherches Level 1":[],
            "Recherches Level 2":[],
            "Maison Level 1":[],
            "Maison Level 2":[],
            "Mine Level 1":[],
            "Mine Level 2":[],
            "Puit Level 1":[],
            "Puit Level 2":[],
            "Scierie Level 1":[],
            "Scierie Level 2":[]
        },
        "tech":{
            "Ferme Level 1":True,
            "Ferme Level 2":False,
            "Usine Level 1":True,
            "Usine Level 2":False,
            "Recherches Level 1":True,
            "Recherches Level 2":False,
            "Maison Level 1":True,
            "Maison Level 2":False,
            "Mine Level 1":True,
            "Mine Level 2":False,
            "Puit Level 1":True,
            "Puit Level 2":False,
            "Scierie Level 1":True,
            "Scierie Level 2":False,
            "MouseDestroy":True,
            "MouseGrab":True
            },
        "Evol":[str(a) for a in Evolution_Pairs.keys()]
    }
    if default == True:  
        with open("../Data/Maps/EEmapdefault", "r") as maploaded:
            WorldData["map"] = json.load(maploaded)

def setgame():
    global WorldData, map, BatTempState, TaskBarMessageCountdown, TaskBarMessage, Biome, GameLayer
    map = WorldData["map"]
    BatTempState = None
    TaskBarMessageCountdown = None
    TaskBarMessage = None
    Biome = "Menu"
    GameLayer = "Game"

def MenuOverlay():
    pyxel.blt(100, 20, 1, 0, 0, 120, 16, 0)
    pyxel.blt(0, 0, 2, 0, 0, 32, 192, 0)
    pyxel.blt(288, 0, 2, 0, 0, 32, 192, 0)
    pyxel.blt(32, 136, 2, 0, 200, 64, 256, 0)
    pyxel.blt(224, 136, 2, 0, 200, 64, 256, 0)
    pyxel.blt(96, 128, 2, 64, 192, 128, 64, 0) 

def Mouse():
    if MouseState == "Base":
        pyxel.blt(pyxel.mouse_x, pyxel.mouse_y, 0, 0, 48, 8, 8, 0)
    elif MouseState == "Destroy":
        pyxel.blt(pyxel.mouse_x, pyxel.mouse_y, 0, 8, 48, 8, 8, 0)
    elif MouseState == "Grab":
        pyxel.blt(pyxel.mouse_x, pyxel.mouse_y, 0, 0, 56, 8, 8, 0)

def Event():
    global WorldData, Pause, GameMenuBat, DescrB
    if int(WorldData["year"]) % 100 == 0 and WorldData["lastyearevent"] != int(WorldData["year"]):
        Pause = True
        GameMenuBat = False
        DescrB = None
        eventshow()
    if int(WorldData["year"]) >= 1000:
        for _ in WorldData["tech"]:
            WorldData["tech"][_] = True

def eventshow():
    global eventpair, eventshowed, Pause
    eventshowed = True
    eventpair = Evolution_Pairs[WorldData["Evol"][0]]
    if 64 <= pyxel.mouse_y <= 112:
        if 32 <= pyxel.mouse_x <= 144:
            if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) == True:
                eventupdate(eventpair[0])
                WorldData["Evol"].pop(0)
                WorldData["lastyearevent"] = int(WorldData["year"])
                eventshowed = False
                Pause = False
        elif 176 <= pyxel.mouse_x <= 288:
            if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) == True:
                eventupdate(eventpair[1])
                WorldData["Evol"].pop(0)
                WorldData["lastyearevent"] = int(WorldData["year"])
                eventshowed = False
                Pause = False

def eventshowdraw():
    pyxel.rect(32, 64, 112, 48, 0)
    pyxel.rectb(32, 64, 112, 48, 8)
    pyxel.rect(176, 64, 112, 48, 0)
    pyxel.rectb(176, 64, 112, 48, 8)
    pyxel.text(34, 76, "Evolution 1: ", 8)
    pyxel.text(37, 82, eventpair[0].name, 7)
    pyxel.text(178, 76, "Evolution 2: ", 8)
    pyxel.text(181, 82, eventpair[1].name, 7)
    if 64 <= pyxel.mouse_y <= 112:
        if 32 <= pyxel.mouse_x <= 144:
            Description(eventpair[0])
        elif 176 <= pyxel.mouse_x <= 288:
            Description(eventpair[1])

def eventupdate(event):
    global WorldData
    WorldData["resource_production"]["metal"] = str(int(WorldData["resource_production"]["metal"]) + int(event.metalPB))
    WorldData["resource_production"]["wood"] = str(int(WorldData["resource_production"]["wood"]) + int(event.woodPB))
    WorldData["resource_production"]["food"] = str(int(WorldData["resource_production"]["food"]) + int(event.foodPB))
    WorldData["resource_production"]["water"] = str(int(WorldData["resource_production"]["water"]) + int(event.waterPB))
    WorldData["resource_production"]["tech_stuff"] = str(int(WorldData["resource_production"]["tech_stuff"]) + int(event.techPB))
    WorldData["stats"]["CO2evol"] = str(float(WorldData["stats"]["CO2evol"]) + float(event.CO2PB))
    WorldData["resource_Cs"]["metal"] = str(int(WorldData["resource_Cs"]["metal"]) + int(event.metalCs))
    WorldData["resource_Cs"]["wood"] = str(int(WorldData["resource_Cs"]["wood"]) + int(event.woodCs))
    WorldData["resource_Cs"]["food"] = str(int(WorldData["resource_Cs"]["food"]) + int(event.foodCs))
    WorldData["resource_Cs"]["water"] = str(int(WorldData["resource_Cs"]["water"]) + int(event.waterCs))
    WorldData["resource_Cs"]["tech_stuff"] = str(int(WorldData["resource_Cs"]["tech_stuff"]) + int(event.techCs))

def Description(upgrade):
    if pyxel.mouse_y > 158:
        if pyxel.mouse_x > 240:
            pyxel.rect(pyxel.mouse_x - 80, pyxel.mouse_y - 25, 80, 25, 0)
            pyxel.rectb(pyxel.mouse_x - 80, pyxel.mouse_y - 25, 80, 25, 8)
            pyxel.text(pyxel.mouse_x - 78, pyxel.mouse_y - 23, upgrade.name, 8)
            pyxel.text(pyxel.mouse_x - 78, pyxel.mouse_y - 15, upgrade.upsides, 7)
            pyxel.text(pyxel.mouse_x - 78, pyxel.mouse_y - 7, upgrade.downsides, 7)
        else:
            pyxel.rect(pyxel.mouse_x, pyxel.mouse_y - 25, 80, 25, 0)
            pyxel.rectb(pyxel.mouse_x, pyxel.mouse_y - 25, 80, 25, 8)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y - 23, upgrade.name, 8)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y - 15, upgrade.upsides, 7)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y - 7, upgrade.downsides, 7)
    else:
        if pyxel.mouse_x > 240:    
            pyxel.rect(pyxel.mouse_x - 80, pyxel.mouse_y, 80, 25, 0)
            pyxel.rectb(pyxel.mouse_x - 80, pyxel.mouse_y, 80, 25, 8)
            pyxel.text(pyxel.mouse_x - 78, pyxel.mouse_y + 2, upgrade.name, 8)
            pyxel.text(pyxel.mouse_x - 78, pyxel.mouse_y + 10, upgrade.upsides, 7)
            pyxel.text(pyxel.mouse_x - 78, pyxel.mouse_y + 18, upgrade.downsides, 7)
        else:
            pyxel.rect(pyxel.mouse_x, pyxel.mouse_y, 80, 25, 0)
            pyxel.rectb(pyxel.mouse_x, pyxel.mouse_y, 80, 25, 8)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y + 2, upgrade.name, 8)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y + 10, upgrade.upsides, 7)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y + 18, upgrade.downsides, 7)

def DescriptionB(bat):
    if pyxel.mouse_y > 158:
        if pyxel.mouse_x > 117:
            pyxel.rect(pyxel.mouse_x - 203, pyxel.mouse_y - 40, 203, 41, 0)
            pyxel.rectb(pyxel.mouse_x - 203, pyxel.mouse_y - 40, 203, 41, 8)
            pyxel.text(pyxel.mouse_x - 201, pyxel.mouse_y - 38, bat.name, 8)
            pyxel.text(pyxel.mouse_x - 201, pyxel.mouse_y - 30, "Cout:", 9)
            pyxel.text(pyxel.mouse_x - 201, pyxel.mouse_y - 22, bat.cost, 7)
            pyxel.text(pyxel.mouse_x - 201, pyxel.mouse_y - 15, "Production:", 9)
            pyxel.text(pyxel.mouse_x - 201, pyxel.mouse_y - 7, bat.prod, 7)
        else:
            pyxel.rect(pyxel.mouse_x, pyxel.mouse_y - 40, 203, 41, 0)
            pyxel.rectb(pyxel.mouse_x, pyxel.mouse_y - 40, 203, 41, 8)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y - 38, bat.name, 8)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y - 30, "Cout:", 9)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y - 22, bat.cost, 7)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y - 15, "Production:", 9)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y - 7, bat.prod, 7)
    else:
        if pyxel.mouse_x > 117:    
            pyxel.rect(pyxel.mouse_x - 203, pyxel.mouse_y, 203, 41, 0)
            pyxel.rectb(pyxel.mouse_x - 203, pyxel.mouse_y, 203, 41, 8)
            pyxel.text(pyxel.mouse_x - 201, pyxel.mouse_y + 2, bat.name, 8)
            pyxel.text(pyxel.mouse_x - 201, pyxel.mouse_y + 10, "Cout:", 9)
            pyxel.text(pyxel.mouse_x - 201, pyxel.mouse_y + 18, bat.cost, 7)
            pyxel.text(pyxel.mouse_x - 201, pyxel.mouse_y + 26, "Production:", 9)
            pyxel.text(pyxel.mouse_x - 201, pyxel.mouse_y + 34, bat.prod, 7)
        else:
            pyxel.rect(pyxel.mouse_x, pyxel.mouse_y, 203, 41, 0)
            pyxel.rectb(pyxel.mouse_x, pyxel.mouse_y, 203, 41, 8)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y + 2, bat.name, 8)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y + 10, "Cout:", 9)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y + 18, bat.cost, 7)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y + 26, "Production:", 9)
            pyxel.text(pyxel.mouse_x + 2, pyxel.mouse_y + 34, bat.prod, 7)

def MouseDelay(lastclic):
    global MouseDelayTimer
    MouseDelayTimer = True if time.time() - lastclic > 0.5 else False

def testcostbat(bat):
    if bat.wood <= int(WorldData["resources"]["wood"]) and bat.metal <= int(WorldData["resources"]["metal"]) and bat.food <= int(WorldData["resources"]["food"]) and bat.water <= int(WorldData["resources"]["water"]) and bat.tech <= int(WorldData["resources"]["tech_stuff"]):
        return {"wood":bat.wood, "metal":bat.metal, "food":bat.food, "water":bat.water, "tech_stuff":bat.tech}
    else: 
        return False

def prodbatupdate(bat, plusmoins = "plus"):
    global WorldData
    if plusmoins == "plus":
        if bat == Lab0 or bat == Lab1:
            WorldData["year_mult"] = str(float(WorldData["year_mult"]) - bat.timeMultS)
        else:
            WorldData["resource_production"]["metal"] = str(int(WorldData["resource_production"]["metal"]) + bat.metalP)
            WorldData["resource_production"]["wood"] = str(int(WorldData["resource_production"]["wood"]) + bat.woodP)
            WorldData["resource_production"]["food"] = str(int(WorldData["resource_production"]["food"]) + bat.foodP)
            WorldData["resource_production"]["water"] = str(int(WorldData["resource_production"]["water"]) + bat.waterP)
            WorldData["resource_production"]["tech_stuff"] = str(int(WorldData["resource_production"]["tech_stuff"]) + bat.techP)
            WorldData["stats"]["CO2evol"] = str(float(WorldData["stats"]["CO2evol"]) + bat.CO2P)
            WorldData["stats"]["birth"] = str(int(WorldData["stats"]["birth"]) + bat.naitP)
            WorldData["stats"]["death"] = str(int(WorldData["stats"]["death"]) + bat.mortP)
    if plusmoins == "moins":
        if bat == Lab0 or bat == Lab1:
            WorldData["year_mult"] = str(float(WorldData["year_mult"]) + bat.timeMultS)
        else:
            WorldData["resource_production"]["metal"] = str(int(WorldData["resource_production"]["metal"]) - bat.metalP)
            WorldData["resource_production"]["wood"] = str(int(WorldData["resource_production"]["wood"]) - bat.woodP)
            WorldData["resource_production"]["food"] = str(int(WorldData["resource_production"]["food"]) - bat.foodP)
            WorldData["resource_production"]["water"] = str(int(WorldData["resource_production"]["water"]) - bat.waterP)
            WorldData["resource_production"]["tech_stuff"] = str(int(WorldData["resource_production"]["tech_stuff"]) - bat.techP)
            WorldData["stats"]["CO2evol"] = str(float(WorldData["stats"]["CO2evol"]) - bat.CO2P)
            WorldData["stats"]["birth"] = str(int(WorldData["stats"]["birth"]) - bat.naitP)
            WorldData["stats"]["death"] = str(int(WorldData["stats"]["death"]) - bat.mortP)        

def update():
    global MouseDelayTimer, lastclic, hold, WorldData, temp, GameMenuBat, MainMenu, cursor, MainMenuLayer, FullScreen, GameLayer, BatTempState, MouseState, TaskBarMessage, hover_menu, debug, DescrB
    MouseDelay(lastclic)

    if pyxel.btnp(pyxel.KEY_EXCLAIM):
        debug = not debug

    if MainMenu == True:
        if MainMenuLayer == "Main":
            if 100 <= pyxel.mouse_x <= 160 and 50 <= pyxel.mouse_y <= 60:
                cursor = [" >"," "," "]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    reset(True)
                    setgame()
                    MainMenu = False
            elif 100 <= pyxel.mouse_x <= 160 and 60 <= pyxel.mouse_y <= 70:
                cursor = [" "," >", " "]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    MainMenuLayer = "Load"
                    lastclic = time.time()
            elif 100 <= pyxel.mouse_x <= 160 and 70 <= pyxel.mouse_y <= 80:
                cursor = [" "," "," >"]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    MainMenuLayer = "Options"
                    lastclic = time.time()
            else:
                cursor = [" "," "," "]

        elif MainMenuLayer == "Load":
            MouseDelay(lastclic)
            if 100 <= pyxel.mouse_x <= 160 and 50 <= pyxel.mouse_y <= 60:
                cursor = [" >"," "," "]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and MouseDelayTimer == True:
                    MainMenuLayer = "LoadMap"
                    lastclic = time.time()
            elif 100 <= pyxel.mouse_x <= 160 and 60 <= pyxel.mouse_y <= 70 and MouseDelayTimer == True:
                cursor = [" "," >", " "]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    MainMenuLayer = "LoadSave"
                    lastclic = time.time()
            else:
                cursor = [" "," "," "]
            if pyxel.btnp(pyxel.KEY_DELETE) or pyxel.btnp(pyxel.KEY_BACKSPACE):
                MainMenuLayer = "Main"

        elif MainMenuLayer == "LoadMap":
            MouseDelay(lastclic)
            if 100 <= pyxel.mouse_x <= 160 and 50 <= pyxel.mouse_y <= 60:
                cursor = [" >"," "," "]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and MouseDelayTimer == True:
                    MouseDelay(lastclic)
                    reset(False)
                    LoadMap("1")
                    setgame()
                    MainMenu = False
            elif 100 <= pyxel.mouse_x <= 160 and 60 <= pyxel.mouse_y <= 70 and MouseDelayTimer == True:
                cursor = [" "," >", " "]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    MouseDelay(lastclic)
                    reset(False)
                    LoadMap("2")
                    setgame()
                    MainMenu = False
            elif 100 <= pyxel.mouse_x <= 160 and 70 <= pyxel.mouse_y <= 80 and MouseDelayTimer == True:
                cursor = [" "," "," >"]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    MouseDelay(lastclic)
                    reset(False)
                    LoadMap("3")
                    setgame()
                    MainMenu = False
            else:
                cursor = [" "," "," "]
            if pyxel.btnp(pyxel.KEY_DELETE) or pyxel.btnp(pyxel.KEY_BACKSPACE):
                MainMenuLayer = "Load"

        elif MainMenuLayer == "LoadSave":
            if 100 <= pyxel.mouse_x <= 160 and 50 <= pyxel.mouse_y <= 60:
                cursor = [" >"," "," "]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    Load("1")
                    setgame()
                    MainMenu = False
            elif 100 <= pyxel.mouse_x <= 160 and 60 <= pyxel.mouse_y <= 70:
                cursor = [" "," >", " "]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    Load("2")
                    setgame()
                    MainMenu = False
            elif 100 <= pyxel.mouse_x <= 160 and 70 <= pyxel.mouse_y <= 80:
                cursor = [" "," "," >"]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    Load("3")
                    setgame()
                    MainMenu = False
            else:
                cursor = [" "," "," "]
            if pyxel.btnp(pyxel.KEY_DELETE) or pyxel.btnp(pyxel.KEY_BACKSPACE):
                MainMenuLayer = "Load"

        elif MainMenuLayer == "Options":
            if 100 <= pyxel.mouse_x <= 160 and 50 <= pyxel.mouse_y <= 60:
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    FullScreen = not FullScreen
                    pyxel.fullscreen(FullScreen)
            if pyxel.btnp(pyxel.KEY_DELETE) or pyxel.btnp(pyxel.KEY_BACKSPACE):
                MainMenuLayer = "Main"
    
    elif MainMenu == False:
        if pyxel.mouse_x // 16 * 16 == 0 and pyxel.mouse_y // 16 * 16 == 192 and endgame_test == False:
            hover_menu = True
        else:
            hover_menu = False

        if hover_menu == True and pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
            if GameLayer == "Game" and endgame_test == False:
                GameLayer = "Menu"
                lastclic = time.time()
            else:
                GameLayer = "Game"
                lastclic = time.time()
        
        if pyxel.btnp(pyxel.KEY_ASTERISK):
            for _ in WorldData["tech"]:
                WorldData["tech"][_] = True

        if GameLayer == "Game":
            endgame_condition()
            if pyxel.btnp(pyxel.KEY_KP_1):
                WorldData["year"] = "2025"
            elif pyxel.btnp(pyxel.KEY_KP_2):
                WorldData["stats"]["people"] = "0"
            
            
            Event()
            if endgame_test == False and Pause == False:
                update_sec()
                if 282 <= pyxel.mouse_x <= 298:
                    for _ in menubat[282]:
                        if _ <= pyxel.mouse_y <= _ + 16 and type(menubat[282][_]) != tuple:
                            DescrB = menubat[282][_] if WorldData["tech"][menubat[282][_].name] == True else None
                            break
                        DescrB = None
                elif 302 <= pyxel.mouse_x <= 318:
                    for _ in menubat[302]:
                        if _ <= pyxel.mouse_y <= _ + 16 and type(menubat[302][_]) != tuple:
                            DescrB = menubat[302][_] if WorldData["tech"][menubat[302][_].name] == True else None
                            break
                        DescrB = None
                else:
                    DescrB = None
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and hold == None and GameMenuBat == True:
                    if 282 <= pyxel.mouse_x < 298 and 2 <= pyxel.mouse_y < 18:
                        MouseState = "Destroy"
                        GameMenuBat = False
                    elif 302 <= pyxel.mouse_x < 318 and 2 <= pyxel.mouse_y < 18:
                        MouseState = "Grab"
                        GameMenuBat = False
                    elif 282 <= pyxel.mouse_x <= 298:
                        for _ in menubat[282]:
                            if _ <= pyxel.mouse_y <= _ + 16:
                                if WorldData["tech"][menubat[282][_].name] == True:
                                    GameMenuBat = False
                                    hold = True
                                    temp = menubat[282][_]
                                    BatTempState = MatchesInv[temp.name]
                    elif 302 <= pyxel.mouse_x <= 318:
                        for _ in menubat[302]:
                            if _ <= pyxel.mouse_y <= _ + 16:
                                if WorldData["tech"][menubat[302][_].name] == True:
                                    GameMenuBat = False
                                    hold = True
                                    temp = menubat[302][_]
                                    BatTempState = MatchesInv[temp.name]
                elif pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and hold == True:
                    testtemp = testcostbat(temp)
                    caseocc = False
                    for _ in WorldData["buildings"]:
                        if (pyxel.mouse_x // 16 * 16, pyxel.mouse_y // 16 * 16) in WorldData["buildings"][_]:
                            caseocc = True
                            break
                    if map[str((pyxel.mouse_y // 16 * 16))][str((pyxel.mouse_x // 16 * 16))] in temp.biome and testtemp != False and caseocc == False:
                        WorldData["buildings"][temp.name].append((pyxel.mouse_x//16*16, pyxel.mouse_y//16*16))
                        for _ in testtemp:
                            WorldData["resources"][_] = str(int(WorldData["resources"][_]) - testtemp[_])
                        prodbatupdate(temp)
                        hold = None
                        temp = None
                    else:
                        TaskBarMessage = "Placement impossible"
                elif pyxel.btnp(pyxel.MOUSE_BUTTON_RIGHT) and hold == True and MouseState != "Grab":
                    hold = None
                    temp = None
                elif MouseState == "Destroy" and pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    for _ in WorldData["buildings"]:
                        for __ in list(WorldData["buildings"][_]):
                            if __[0] <= pyxel.mouse_x <= __[0]+16 and __[1] <= pyxel.mouse_y <= __[1]+16:
                                WorldData["buildings"][_].remove((pyxel.mouse_x//16*16, pyxel.mouse_y//16*16))
                                for ___ in Buildings:
                                    if ___.name == _:
                                        batt = ___
                                        break
                                prodbatupdate(batt, plusmoins="moins")
                                MouseState = "Base"
                                break
                elif MouseState == "Destroy" and pyxel.btnp(pyxel.MOUSE_BUTTON_RIGHT):
                    MouseState = "Base"
                elif MouseState == "Grab" and pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                    for _ in WorldData["buildings"]:
                        for __ in list(WorldData["buildings"][_]):
                            if __[0] <= pyxel.mouse_x < __[0]+16 and __[1] <= pyxel.mouse_y < __[1]+16:
                                hold = True
                                BatTempState = MatchesInv[_]
                                for b in Buildings:
                                    if b.name == _:
                                        temp = b
                                        break
                                WorldData["buildings"][_].remove(__)
                                WorldData["resources"]["wood"] = str(int(WorldData["resources"]["wood"])+ temp.wood)
                                WorldData["resources"]["metal"] = str(int(WorldData["resources"]["metal"]) + temp.metal)
                                WorldData["resources"]["food"] = str(int(WorldData["resources"]["food"]) + temp.food)
                                WorldData["resources"]["water"] = str(int(WorldData["resources"]["water"]) + temp.water)
                                WorldData["resources"]["tech_stuff"] = str(int(WorldData["resources"]["tech_stuff"]) + temp.tech)
                                break
                elif MouseState == "Grab" and pyxel.btnp(pyxel.MOUSE_BUTTON_RIGHT):
                    if hold == True:
                        WorldData["resources"]["wood"] = str(int(WorldData["resources"]["wood"]) - temp.wood)
                        WorldData["resources"]["metal"] = str(int(WorldData["resources"]["metal"]) - temp.metal)
                        WorldData["resources"]["food"] = str(int(WorldData["resources"]["food"]) - temp.food)
                        WorldData["resources"]["water"] = str(int(WorldData["resources"]["water"]) - temp.water)
                        WorldData["resources"]["tech_stuff"] = str(int(WorldData["resources"]["tech_stuff"]) - temp.tech)
                        prodbatupdate(temp, plusmoins="moins")
                        hold = None
                        temp = None
                    MouseState = "Base"
                if pyxel.btnp(pyxel.KEY_E):
                    GameMenuBat = not GameMenuBat
                if pyxel.btnp(pyxel.KEY_SPACE):
                    GameLayer = "Menu"

        if GameLayer == "Menu":
            if pyxel.btnp(pyxel.KEY_F1):
                MainMenu = True
                MainMenuLayer = "Main"
            if 100 <= pyxel.mouse_x <= 160 and 50 <= pyxel.mouse_y <= 60:
                cursor = [" >"," "," "]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and MouseDelayTimer == True:
                    GameLayer = "Options"
                    lastclic = time.time()
            if 100 <= pyxel.mouse_x <= 160 and 60 <= pyxel.mouse_y <= 70:
                cursor = [" "," >"," "]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and MouseDelayTimer == True:
                    GameLayer = "Stats"
                    lastclic = time.time()
            if 100 <= pyxel.mouse_x <= 160 and 70 <= pyxel.mouse_y <= 80:
                cursor = [" "," "," >"]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and MouseDelayTimer == True:
                    GameLayer = "Save"
            if pyxel.btnp(pyxel.KEY_DELETE) or pyxel.btnp(pyxel.KEY_BACKSPACE):
                GameLayer = "Game"

        if GameLayer == "Save":
            if 100 <= pyxel.mouse_x <= 160 and 50 <= pyxel.mouse_y <= 60:
                cursor = [" >"," "," "]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and MouseDelayTimer == True:
                    Save("1")
            elif 100 <= pyxel.mouse_x <= 160 and 60 <= pyxel.mouse_y <= 70:
                cursor = [" "," >", " "]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and MouseDelayTimer == True:
                    Save("2")
            elif 100 <= pyxel.mouse_x <= 160 and 70 <= pyxel.mouse_y <= 80:
                cursor = [" "," "," >"]
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and MouseDelayTimer == True:
                    Save("3")
            else:
                cursor = [" "," "," "]
            if pyxel.btnp(pyxel.KEY_DELETE) or pyxel.btnp(pyxel.KEY_BACKSPACE):
                GameLayer = "Menu"
                
        if GameLayer == "Options":
            if 100 <= pyxel.mouse_x <= 160 and 50 <= pyxel.mouse_y <= 60:
                cursor = [" >"," "," "]
                MouseDelay(lastclic)
                if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and MouseDelayTimer == True:
                    FullScreen = not FullScreen
                    pyxel.fullscreen(FullScreen)
            if pyxel.btnp(pyxel.KEY_DELETE) or pyxel.btnp(pyxel.KEY_BACKSPACE):
                GameLayer = "Menu"

        if GameLayer == "Stats":
            if pyxel.btnp(pyxel.KEY_DELETE) or pyxel.btnp(pyxel.KEY_BACKSPACE):
                GameLayer = "Menu"

    if pyxel.btnp(pyxel.KEY_ESCAPE):
        pyxel.quit()

    pyxel.cls(0)

def draw():
    pyxel.bltm(0, 0, 0, 0, 0, pyxel.width, pyxel.height)

    if time.time() - start_time < 2:
        pyxel.cls(0)
        pyxel.blt(100, 88, 1, 0, 0, 120, 16)
        return
    if MainMenu == True:
        MenuOverlay()
        for _ in range(5):
            pyxel.blt(0 + (_ * 64), 192, 1, 0, 16, 64, 16, 0)
        if MainMenuLayer == "Main":
            pyxel.text(100, 50, cursor[0] + " Commencer", 3)
            pyxel.text(100, 60, cursor[1] + " Charger", 3)
            pyxel.text(100, 70, cursor[2] + " Options", 3)
            pyxel.text(100, 90, "[ESC] Quitter le jeu", 8)
        elif MainMenuLayer == "Load":
            pyxel.text(100, 50, cursor[0] + " Charger une carte", 3)
            pyxel.text(100, 60, cursor[1] + " Charger une sauvegarde", 3)
            pyxel.text(100, 90, "[DEL] Retour", 8)
        elif MainMenuLayer == "LoadMap":
            pyxel.text(100, 50, cursor[0] + " Carte Custom 1", 3)
            pyxel.text(100, 60, cursor[1] + " Carte Custom 2", 3)
            pyxel.text(100, 70, cursor[2] + " Carte Custom 3", 3)
            pyxel.text(100, 90, "[DEL] Retour", 8)
        elif MainMenuLayer == "LoadSave":
            pyxel.text(100, 50, cursor[0] + " Emplacement 1", 3)
            pyxel.text(100, 60, cursor[1] + " Emplacement 2", 3)
            pyxel.text(100, 70, cursor[2] + " Emplacement 3", 3)
            pyxel.text(100, 90, "[DEL] Retour", 8)
        elif MainMenuLayer == "Options":
            pyxel.text(100, 50, "Plein ecran", 3)
            pyxel.text(188, 50, ("Oui" if FullScreen else "Non"), 3)
            pyxel.text(100, 90, "[DEL] Retour", 8)

    elif MainMenu == False:
        biomedetect()
        if GameLayer == "Game":
            for _ in map:
                for __ in map[_]:
                    pyxel.blt(int(__), int(_), 0, map[_][__][0], map[_][__][1], 16, 16)
            
            for _ in WorldData["buildings"]:
                for __ in Buildings:
                    if __.name == _:
                        bat = __
                for __ in WorldData["buildings"][_]:
                    pyxel.blt(__[0], __[1], 0, MatchesInv[bat.name][0], MatchesInv[bat.name][1], 16, 16, 0)  
            
            if temp != None: 
                pyxel.blt(pyxel.mouse_x//16*16, pyxel.mouse_y//16*16, 0, temp.coX, temp.coY, 16, 16, 0)
            
            if eventshowed == True:
                eventshowdraw()

            if GameMenuBat == True:
                pyxel.rect(280, 0, 40, 192, 1)
                for _ in menubat:
                    for __ in menubat[_]:
                        if __ != 2 and menubat[_][__].name in WorldData["tech"] and WorldData["tech"][menubat[_][__].name] == True:
                            pyxel.blt(_, __, 0, menubat[_][__].coX, menubat[_][__].coY, 16, 16, 0)
                        if __ == 2:
                            pyxel.blt(_, __, 0, menubat[_][__][0], menubat[_][__][1], 16, 16, 0)
                if DescrB != None:
                    DescriptionB(DescrB)



            if endgame_show == True:
                if endgame_anim_layer == 1:
                    endgame_anim()
                    pyxel.text(66, 50, "Partie finie !", 7)
                    pyxel.text(66, 60, "Cause: " + "Vous etes arrives en l'an 2026" if endgame_cause == "year" else "Cause: " + "Tous vos humains sont morts", 12)
                    pyxel.text(66, 70, "Vous allez maintenant avoir un recapitulatif ", 7)
                    pyxel.text(66, 80, "de votre partie", 7)
                    pyxel.text(66, 128, "Appuyez sur ESPACE pour continuer", 8)
                if endgame_anim_layer == 2:
                    endgame_anim()
                    pyxel.text(66, 50, "Voyons deja votre nombre de batiments :", 7)
                    pyxel.text(66, 60, "Nombre d'habitations: " + str(len(WorldData["buildings"]["Maison Level 1"]) + len(WorldData["buildings"]["Maison Level 2"])), 12)
                    pyxel.text(66, 70, "Nombre de fermes: " + str(len(WorldData["buildings"]["Ferme Level 1"]) + len(WorldData["buildings"]["Ferme Level 2"])), 12)
                    pyxel.text(66, 80, "Nombre d'usines / recherches: " + str(len(WorldData["buildings"]["Usine Level 1"]) + len(WorldData["buildings"]["Usine Level 2"]) + len(WorldData["buildings"]["Recherches Level 1"]) + len(WorldData["buildings"]["Recherches Level 2"])), 12)
                    pyxel.text(66, 90, "Nombre d'exploitations de ressources: " + str(len(WorldData["buildings"]["Mine Level 1"]) + len(WorldData["buildings"]["Mine Level 2"]) + len(WorldData["buildings"]["Puit Level 1"]) + len(WorldData["buildings"]["Puit Level 2"]) + len(WorldData["buildings"]["Scierie Level 1"]) + len(WorldData["buildings"]["Scierie Level 2"])), 12)
                    pyxel.text(66, 100, "Belle ville !", 7)
                    pyxel.text(66, 128, "Appuyez sur ESPACE pour continuer", 8)
                if endgame_anim_layer == 3:
                    endgame_anim()
                    pyxel.text(66, 50, "Votre population finale etait de " + WorldData["stats"]["people"] + " habitants", 12)
                    pyxel.text(66, 60, "Morts par an: " + WorldData["stats"]["death"] + ", naissances par an: " + WorldData["stats"]["birth"], 12)
                    pyxel.text(66, 70, "Votre taux de CO2 dans l'air etait de " + WorldData["stats"]["CO2"] + " ppm", 12)
                    if couleur_ppm == 8:
                        pyxel.text(66, 80, "Beaucoup de pollutions dans l'air !", 7)
                    elif couleur_ppm == 9:
                        pyxel.text(66, 80, "Peut faire mieux en taux de CO2", 7)
                    else:
                        pyxel.text(66, 80, "Felicitation, taux de CO2 acceptable", 7)
                    pyxel.text(66, 128, "Appuyez sur ESPACE pour retourner au menu principal", 8)

        if GameLayer == "Menu":
            MenuOverlay()
            pyxel.text(100, 50, cursor[0] + " Options", 3)
            pyxel.text(100, 60, cursor[1] + " Statistiques", 3)
            pyxel.text(100, 70, cursor[2] + " Sauvegarder", 3)
            pyxel.text(100, 90, "[ENTER] Retour", 8)
            pyxel.text(100, 100, "[F1] Quitter la partie", 8)
            pyxel.text(100, 110, "[ESC] Quitter le jeu", 8)

        if GameLayer == "Save":
            MenuOverlay()
            pyxel.text(100, 50, cursor[0] + " Emplacement 1", 3)
            pyxel.text(100, 60, cursor[1] + " Emplacement 2", 3)
            pyxel.text(100, 70, cursor[2] + " Emplacement 3", 3)
            pyxel.text(100, 90, "[DEL] Retour", 8)

        if GameLayer == "Options":
            MenuOverlay()
            pyxel.text(100, 50, cursor[0] + " Plein ecran", 3)
            pyxel.text(188, 50, ("Oui" if FullScreen else "Non"), 3)
            pyxel.text(100, 60, cursor[1] + " Sauvegarder", 3)
            pyxel.text(100, 90, "[DEL] Retour", 8)

        if GameLayer == "Stats":
            MenuOverlay()
            pyxel.text(50, 50, "Naissances: " + WorldData["stats"]["birth"] + "/an", 7)
            pyxel.text(160, 50, "Deces: " + str(int(WorldData["stats"]["death"]) + int(round(float(WorldData["stats"]["CO2"]))/100)) + "/an", 7)
            pyxel.text(50, 65, "Rejet de CO2: +" + str(round(float(WorldData["stats"]["CO2evol"]), 2)) + "ppm/an", 7)
            pyxel.text(160, 65, "Production de metal: " + str(int(WorldData["resource_production"]["metal"]) - int(WorldData["resource_Cs"]["metal"])) + "/an", 7)
            pyxel.text(50, 80, "Production de bois: " + str(int(WorldData["resource_production"]["wood"]) - int(WorldData["resource_Cs"]["wood"])) + "/an", 7)
            pyxel.text(160, 80, "Production de nourriture: " + str(int(WorldData["resource_production"]["food"]) - int(WorldData["resource_Cs"]["food"])) + "/an", 7)
            pyxel.text(50, 95, "Production d'eau: " + str(int(WorldData["resource_production"]["water"]) - int(WorldData["resource_Cs"]["water"])) + "/an", 7)
            pyxel.text(160, 95, "Production d'objets tech: " + str(int(WorldData["resource_production"]["tech_stuff"]) - int(WorldData["resource_Cs"]["tech_stuff"])) + "/an", 7)
            pyxel.text(100, 110, "[DEL] Retour", 8)
        
        TaskBarShow()

    
    if debug == True:
        pyxel.text(0, 0, "CO: " + str(pyxel.mouse_x) + ", " + str(pyxel.mouse_y) + "   frames: " + str(pyxel.frame_count), 7)
    Mouse()

set()
start()
while True:
    pyxel.run(update, draw)