
import os
from turtledemo.paint import switchupdown

import pygame as pg
import settings as st

_FONTS={

}
def load_image(filename,size=None):
    """загружает картинку из папки асетс если передан размер то оно растягивает до нудного размера """
    path = os.path.join(st.IMG_DIR, filename)
    image = pg.image.load(path).convert_alpha()
    if size is not None:
        image = pg.transform.scale(image, size)

    return image
def load_all_images():
    images = {}
    images["office"]=load_image("office.png",(st.WIDTH,st.HEIGHT))
    door_size = (st.LEFT_DOOR_RECT[2],st.LEFT_DOOR_RECT[3])
    images["door_left"]=load_image("door_left_closed.png",door_size)
    images["door_right"] = load_image("door_right_closed.png", door_size)
    monitor_size = (st.MONITOR_RECT[2],st.MONITOR_RECT[3])
    for id in st.ROOMS :
        images["cam_"+id]=load_image(f"cam_{id}.png",monitor_size)
    for animatronic in st.ANIMATRONICS :
        images["anim_"+animatronic] = load_image(f"anim_{animatronic}.png",st.ANIM_SIZE)
    return images
def get_font(size):
    """эта функция даёт шрифт из размера """
    if size not in _FONTS:
        _FONTS[size]=pg.font.SysFont(st.FONT_NAME,size,bold=True)
    return _FONTS[size]
def draw_text(screen,text,x,y,size=24, color=st.COLORS["white"],center=False):
    """она возращает прямоугольник в которм текст расположение и размер"""
    surface = get_font(size).render(text,True,color)
    rect = surface.get_rect()
    if center:
        rect.center = (x,y)
    else:
        rect.topleft = (x,y)
    screen.blit(surface,rect)
    return rect
def draw_office(screen,images,doors,mouse_pos):
    """рисуте объекты офиса виде прямоугольников,нам нужно передать экран на которм будем рисовать """
    screen.blit(images["office"],(0,0))
    draw_door(screen,images, st.LEFT_DOOR_RECT,"left","A",doors["left"],mouse_pos)
    draw_door(screen,images, st.RIGHT_DOOR_RECT,"right", "D", doors["right"], mouse_pos)
def draw_door(screen,images,rect_tuple,side,key_hint,close,mouse_pos):
    """рисует на экране несколько прямоугольников пол и размеры и кординаты,и проверяет наведен ли курсор мыши на дверь
    ,если игрок близок то дверь подсевечивается,если дверь заперта то она отображается серым,если дверь открыта она отображается черным,нам нужно
    передать экран,кортеж из данных прямоуглоьника,key_hint,параментр который хранит закрыта ли дверь ,положения курсора """
    c = st.COLORS
    rect = pg.Rect(rect_tuple)

    hovered = rect.collidepoint(mouse_pos)
    if close:
        screen.blit(images["door_"+side],rect.topleft)
    else:
        pg.draw.rect(screen,c["black"],rect)
    if hovered:
        border_color = c["white"]
    else:
        border_color = c["light_gray"]
    pg.draw.rect(screen,border_color,rect,4)
    if close:
        state,color = "Закрыта",c["green"]
    else:
        state,color =  "Открыта",c["light_gray"]
    draw_text(screen,state,rect.centerx,rect.bottom+16,18,color,center=True)
    draw_text(screen,f"[{key_hint}]",rect.centerx,rect.top-16,18,c["light_gray"],center=True)
def draw_hud(screen,hour,energy):
    """отвечает за отображение важной игровой информации на экране,за время за какая ночь и за энергию,мы передаем сюда экрна,часы,энергия"""
    c = st.COLORS
    draw_text(screen,f"{hour}AM",0.083*st.WIDTH,0,34,c["white"])
    draw_text(screen,"NIGHT 1",0.083*st.WIDTH,34,34,c["white"])
    draw_text(screen,f"ENERGY:{energy}%",0.825*st.WIDTH,0,34,c["white"])
    draw_energy_bar(screen,energy)
def draw_energy_bar(screen,energy):
    """рисует полоску энергий,мы предаем сюда экран и энергию. """
    c = st.COLORS
    x,y,w,h=st.ENERGY_BAR_RECT
    pg.draw.rect(screen,c["dark"],(x,y,w,h))
    filled=int(w*energy/100)
    if energy <= st.ENERGY_LOW:
        color = c["red"]
    elif energy <= st.ENERGY_PRE_LOW :
        color = c["yellow"]
    else:
        color = c["green"]

    pg.draw.rect(screen,color,(x,y,filled,h))
    pg.draw.rect(screen,c["light_gray"],(x,y,w,h),2)
def make_camera_buttons():
    """возращает расположениий камер и кнопок. """
    step = st.CAM_BTN_GAP + st.CAM_BTN_W
    total = step*len(st.CAMERAS)-st.CAM_BTN_GAP
    start_x =( st.WIDTH - total)//2
    return [pg.Rect(start_x + i * step, st.CAM_BTN_Y,st.CAM_BTN_W,st.CAM_BTN_H)for i ,name in enumerate(st.CAMERAS)]
def draw_button(screen,rect,text,active=False,hovered=False):
    """отвечате просто за динамику за отобрадение кнопки их цвета ,мы предаем сюда экран ,прямоугольник ,текст,состояние кнопки,для того что бы
    наведен ли курсор"""
    c = st.COLORS
    if active:
        bg,bordr,fg=c["blue"],c["white"],c["white"]
    elif hovered:
        bg,bordr,fg=c["gray"],c["white"],c["white"]
    else :
        bg,bordr,fg=c["dark"],c["light_gray"],c["light_gray"]
    pg.draw.rect(screen,bg,rect)
    pg.draw.rect(screen,bordr,rect,2)
    draw_text(screen,text,rect.centerx,rect.centery,18,fg,center=True)

def toggle_door(doors,side,switches):
    doors[side] = not doors[side]
    switches[side] += 1

def handle_click(pos,doors,buttons,current_cam,switches):
    if pg.Rect(st.LEFT_DOOR_RECT).collidepoint(pos):
        toggle_door(doors,"left",switches)
        return current_cam
    if pg.Rect(st.RIGHT_DOOR_RECT).collidepoint(pos):
        toggle_door(doors,"right",switches)
        return current_cam
    for i,rect in enumerate(buttons):
        if rect.collidepoint(pos):
            return None if current_cam == i else i
    return current_cam
def draw_camera(screen,images,cam_index,position):
    c=st.COLORS
    screen.fill(c["black"])
    room_id = st.CAMERAS[cam_index]
    monitor = pg.Rect(st.MONITOR_RECT)
    screen.blit(images["cam_"+room_id.lower()],monitor.topleft)
    here = [anim_id for anim_id,room in position.items() if room == room_id]
    for i, anim_id in enumerate(here):
       x = monitor.left + int(0.1*monitor.width) + i*(st.ANIM_SIZE[0] + 60)
       y = monitor.bottom - st.ANIM_SIZE[1] - 20
       screen.blit(images["anim_" + anim_id], (x, y))
    pg.draw.rect(screen,c["light_gray"],monitor,4)
    draw_text(screen,f"CAM {cam_index+1}",monitor.left+20,monitor.top+15 ,24,c["red"])
    label_width = get_font(24).size(st.ROOMS[room_id.lower()])[0]
    draw_text(screen,st.ROOMS[room_id.lower()],monitor.right-20-label_width,monitor.top+15 ,24,c["white"])
def main():

    pg.init()
    screen = pg.display.set_mode((st.WIDTH, st.HEIGHT))
    pg.display.set_caption(st.TITLE)
    clock = pg.time.Clock()
    images =  load_all_images()
    doors = {"left":False, "right":False}
    switches = {"left":0, "right":0}
    buttons = make_camera_buttons()
    current_cam =  None
    hour = 12
    positions = {"runner":"hall","hider": "fitting_room","blocker":  "kitchen"}
    energy = 100


    running = True
    while running:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                current_cam = handle_click(event.pos,doors,buttons,current_cam,switches)
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    running = False
                elif event.key == pg.K_a:
                    toggle_door(doors,"left",switches)
                elif event.key == pg.K_d:
                    toggle_door(doors,"right",switches)
                elif pg.K_1 <= event.key < pg.K_1 + len(st.CAMERAS):
                    current_cam = event.key - pg.K_1
        mouse_pos = pg.mouse.get_pos()
        if current_cam is None:
            draw_office(screen,images,doors,mouse_pos) #добавить обработку событиий когда отрисовываем камеру
        else:
            draw_camera(screen,images,current_cam,positions)
        for i,rect in enumerate(buttons):
            draw_button(screen,rect,st.CAMERAS[i],active=(current_cam==i),hovered=rect.collidepoint(mouse_pos))
        draw_hud(screen,hour,energy)

        pg.display.flip()
        clock.tick(st.FPS)
    pg.quit()
if __name__ == "__main__":
    main()
