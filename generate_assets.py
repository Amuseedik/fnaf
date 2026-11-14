import os
import random
import pygame as pg
import settings as st

W, H = st.WIDTH, st.HEIGHT
MON_W, MON_H = st.MONITOR_RECT[2], st.MONITOR_RECT[3]
c = st.COLORS


def save(surface, name):
    pg.image.save(surface, os.path.join(st.IMG_DIR, name))
    print("создан", name)


def add_noise(surf, amount=1500):
    """Помехи, как на старой камере наблюдения."""
    w, h = surf.get_size()
    for _ in range(amount):
        g = random.randint(60, 140)
        surf.set_at((random.randrange(w), random.randrange(h)), (g, g, g))


def make_office():
    """Тот же офис, что Амир рисовал прямоугольниками, только теперь это картинка."""
    s = pg.Surface((W, H))
    s.fill(c["wall"])
    floor_rects = [
        (0.075*W, 0.072*H, 0.1*W, 0.19*H),
        (0.25*W, 0, 0.5*W, 0.42*H),
        (0.825*W, 0.072*H, 0.1*W, 0.19*H),
        (0, 0.29*H, 0.066*W, 0.048*H),
        (0, 0.33*H, 0.17*W, 0.33*H),
        (0, 0.76*H, W, 0.24*H),
        (0.5*W, 0.62*H, 0.17*W, 0.14*H),
        (0.75*W, 0.24*H, 0.033*W, 0.095*H),
        (0.93*W, 0.29*H, 0.066*W, 0.048*H),
        (0.83*W, 0.33*H, 0.17*W, 0.33*H),
    ]
    for r in floor_rects:
        pg.draw.rect(s, c["floor"], r)
    # Дверные проёмы - тёмные. Закрытая дверь будет рисоваться ПОВЕРХ них.
    for r in (st.LEFT_DOOR_RECT, st.RIGHT_DOOR_RECT):
        pg.draw.rect(s, c["black"], r)
        pg.draw.rect(s, c["light_gray"], r, 4)
    save(s, "office.png")


def make_door(name):
    """Закрытая дверь - железная плита с рёбрами и жёлто-чёрной полосой."""
    w, h = st.LEFT_DOOR_RECT[2], st.LEFT_DOOR_RECT[3]
    s = pg.Surface((w, h))
    s.fill(c["gray"])
    for y in range(20, h - 40, 40):
        pg.draw.line(s, c["light_gray"], (10, y), (w - 10, y), 3)
    stripe = pg.Rect(0, h - 36, w, 22)
    pg.draw.rect(s, c["yellow"], stripe)
    for x in range(-20, w, 30):
        pg.draw.polygon(s, c["black"], [(x, stripe.bottom), (x + 15, stripe.bottom),
                                        (x + 35, stripe.top), (x + 20, stripe.top)])
    pg.draw.rect(s, c["light_gray"], (0, 0, w, h), 4)
    save(s, name)


def room_base():
    s = pg.Surface((MON_W, MON_H))
    s.fill((30, 32, 40))
    floor_y = int(MON_H * 0.68)
    pg.draw.rect(s, (24, 25, 30), (0, floor_y, MON_W, MON_H - floor_y))
    pg.draw.line(s, (70, 72, 82), (0, floor_y), (MON_W, floor_y), 2)
    return s, floor_y


def make_cam_hall():
    s, fy = room_base()
    # коридор уходит вдаль
    cx = MON_W // 2
    pg.draw.polygon(s, (20, 21, 26), [(cx - 120, fy - 220), (cx + 120, fy - 220),
                                      (cx + 120, fy), (cx - 120, fy)])
    pg.draw.line(s, (70, 72, 82), (0, MON_H), (cx - 120, fy), 2)
    pg.draw.line(s, (70, 72, 82), (MON_W, MON_H), (cx + 120, fy), 2)
    # двери по бокам
    for x in (int(MON_W * 0.12), int(MON_W * 0.75)):
        pg.draw.rect(s, (55, 45, 38), (x, fy - 260, int(MON_W * 0.11), 260))
        pg.draw.circle(s, (150, 140, 90), (x + int(MON_W * 0.09), fy - 130), 6)
    # лампа
    pg.draw.line(s, (90, 90, 90), (cx, 0), (cx, 50), 2)
    pg.draw.circle(s, (230, 220, 150), (cx, 60), 14)
    add_noise(s)
    save(s, "cam_hall.png")


def make_cam_fitting_room():
    s, fy = room_base()
    # три кабинки со шторками
    cab_w = int(MON_W * 0.18)
    for i in range(3):
        x = int(MON_W * 0.12) + i * (cab_w + 40)
        pg.draw.line(s, (120, 120, 120), (x, 40), (x + cab_w, 40), 4)     # карниз
        for k in range(0, cab_w, 18):                                       # складки шторы
            color = (110, 30, 40) if (k // 18) % 2 == 0 else (90, 22, 32)
            pg.draw.rect(s, color, (x + k, 44, 18, fy - 60))
    # зеркало справа
    mx = int(MON_W * 0.8)
    pg.draw.rect(s, (60, 80, 95), (mx, 60, int(MON_W * 0.12), fy - 100))
    pg.draw.rect(s, (150, 150, 150), (mx, 60, int(MON_W * 0.12), fy - 100), 4)
    add_noise(s)
    save(s, "cam_fitting_room.png")


def make_cam_kitchen():
    s, fy = room_base()
    # верхние шкафчики
    for i in range(5):
        x = int(MON_W * 0.08) + i * int(MON_W * 0.11)
        pg.draw.rect(s, (70, 60, 50), (x, 40, int(MON_W * 0.1), 110))
        pg.draw.rect(s, (40, 34, 28), (x, 40, int(MON_W * 0.1), 110), 3)
    # столешница
    pg.draw.rect(s, (85, 85, 90), (int(MON_W * 0.08), fy - 140, int(MON_W * 0.55), 140))
    pg.draw.rect(s, (130, 130, 135), (int(MON_W * 0.08), fy - 150, int(MON_W * 0.55), 14))
    # плита с конфорками
    for i in range(2):
        pg.draw.circle(s, (20, 20, 20), (int(MON_W * 0.45) + i * 70, fy - 145), 22, 5)
    # холодильник
    fx = int(MON_W * 0.75)
    pg.draw.rect(s, (190, 195, 200), (fx, fy - 330, int(MON_W * 0.12), 330))
    pg.draw.line(s, (120, 120, 120), (fx, fy - 210), (fx + int(MON_W * 0.12), fy - 210), 3)
    pg.draw.rect(s, (90, 90, 90), (fx + 12, fy - 300, 8, 60))
    add_noise(s)
    save(s, "cam_kitchen.png")


def make_cam_vent():
    """Камера VENT - вентиляция."""
    s = pg.Surface((MON_W, MON_H))
    s.fill((15, 16, 20))
    cx, cy = MON_W // 2, MON_H // 2
    for k in range(6):                          # квадраты уходят вглубь трубы
        w = MON_W - k * MON_W // 7
        h = MON_H - k * MON_H // 7
        pg.draw.rect(s, (60 - k * 8, 62 - k * 8, 70 - k * 8), (cx - w // 2, cy - h // 2, w, h), 3)
    add_noise(s, 2500)
    save(s, "cam_vent.png")


def make_animatronic(name, body_color, eye_color):
    """Манекен на ПРОЗРАЧНОМ фоне - поэтому SRCALPHA."""
    w, h = 170, 300
    s = pg.Surface((w, h), pg.SRCALPHA)
    pg.draw.rect(s, (40, 40, 45), (55, 210, 22, 90))                 # ноги
    pg.draw.rect(s, (40, 40, 45), (93, 210, 22, 90))
    pg.draw.polygon(s, body_color, [(35, 85), (135, 85), (120, 215), (50, 215)])  # туловище
    pg.draw.rect(s, body_color, (15, 90, 20, 100))                    # руки
    pg.draw.rect(s, body_color, (135, 90, 20, 100))
    pg.draw.circle(s, (210, 205, 190), (85, 45), 40)                  # голова
    pg.draw.circle(s, eye_color, (70, 40), 8)                         # глаза
    pg.draw.circle(s, eye_color, (100, 40), 8)
    pg.draw.arc(s, (60, 50, 50), (60, 45, 50, 30), 3.4, 6.0, 3)       # улыбка
    font = pg.font.SysFont(st.FONT_NAME, 18, bold=True)
    label = font.render(st.ANIMATRONICS[name], True, (240, 240, 240))
    s.blit(label, label.get_rect(center=(85, 140)))
    save(s, f"anim_{name}.png")


def main():
    os.makedirs(st.IMG_DIR, exist_ok=True)
    os.makedirs(st.SOUND_DIR, exist_ok=True)     # звуки появятся на занятии 5
    random.seed(1)
    make_office()
    make_door("door_left_closed.png")
    make_door("door_right_closed.png")
    make_cam_hall()
    make_cam_fitting_room()
    make_cam_kitchen()
    make_cam_vent()
    make_animatronic("runner", (150, 35, 35), (255, 60, 60))
    make_animatronic("hider", (80, 40, 110), (200, 255, 200))
    make_animatronic("blocker", (40, 70, 130), (255, 200, 60))
    print("Готово! Картинки лежат в", st.IMG_DIR)


if __name__ == "__main__":
    main()