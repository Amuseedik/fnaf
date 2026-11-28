import pygame
import os
pygame.init()

info = pygame.display.Info()

WIDTH = info.current_w # 1707
HEIGHT = info.current_h # 1067
FPS = 60
TITLE = "FNAF"
COLORS = {
    "black": (0, 0, 0),
    "red": (255, 0, 0) ,
    "green": (0, 255, 0) ,
    "yellow": (255, 255, 0) ,
    "blue": (0, 0, 255),
    "orange": (255, 165, 0),
    "white": (255, 255, 255),

    "light_gray": (120, 126, 140),
    "gray": (128, 128, 128),
    "dark" : (18,20,26),
    "wall": (82, 78, 68),  # тусклая серо-бежевая стена
    "floor": (45, 43, 40),  # тёмный пол
    "desk": (92, 58, 38)  # старый деревянный стол
}
FONT_NAME = "arial"
LEFT_DOOR_RECT = (int(0.02 * WIDTH), int(0.33*HEIGHT), int(0.13*WIDTH),int(0.33*HEIGHT))

RIGHT_DOOR_RECT = (int(0.85*WIDTH),int(0.33*HEIGHT),int(0.13*WIDTH),int(0.33*HEIGHT))

FLOOR_Y = int(600)

DESK_RECT = (int(350), int(430), int(580), int(220))

ENERGY_BAR_RECT = (int(0.825*WIDTH),int(34),int(0.1*WIDTH),int(34))

ENERGY_LOW = int(10)

ENERGY_PRE_LOW = 30

CAM_BTN_W = int(0.1*WIDTH)

CAM_BTN_GAP = int(0.03*WIDTH)
CAM_BTN_Y =  int(0.9*HEIGHT)
CAM_BTN_H = int(0.047*HEIGHT)
CAMERAS = ["HALL","FITTING_ROOM","KITCHEN"]
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
IMG_DIR = os.path.join(ASSETS_DIR, "img")
SOUND_DIR = os.path.join(ASSETS_DIR, "sound")
MONITOR_RECT = (int(0.05*WIDTH), int(0.12*HEIGHT), int(0.9*WIDTH), int(0.65*HEIGHT))
ROOMS = {
    "hall": "HALL",
    "fitting_room": "FITTING_ROOM",
    "kitchen": "KITCHEN",
}
ANIMATRONICS = {
    "runner": "RUNNER",
    "hider": "HIDER",
    "blocker": "BLOCKER",
}
ANIM_SIZE = (int(0.17*HEIGHT), int(0.3*HEIGHT))

