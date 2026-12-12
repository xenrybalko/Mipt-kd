
import pygame
from pygame.draw import rect, ellipse, polygon, circle, arc, line

pygame.init()

FPS = 30
screen = pygame.display.set_mode((500, 700))

# Цвета
WALL_COLOR = (84, 72, 0)
FLOOR_COLOR = (130, 112, 0)
WINDOW_FRAME = (210, 235, 240)
WINDOW_GLASS = (135, 206, 235)
CAT_COLOR = (205, 115, 65)
CAT_OUTLINE = (60, 35, 15)
EYE_GREEN = (120, 200, 40)
EAR_PINK = (235, 175, 160)
YARN_GRAY = (150, 150, 150)

# 1. Фон: стена и пол
rect(screen, WALL_COLOR, (0, 0, 500, 380))
rect(screen, FLOOR_COLOR, (0, 380, 500, 320))

# 2. Окно на стене
rect(screen, WINDOW_FRAME, (275, 25, 195, 275))
rect(screen, WINDOW_GLASS, (290, 40, 75, 100))
rect(screen, WINDOW_GLASS, (380, 40, 75, 100))
rect(screen, WINDOW_GLASS, (290, 155, 75, 130))
rect(screen, WINDOW_GLASS, (380, 155, 75, 130))

# 3. Хвост кота (рисуем до туловища, чтобы основание уходило за спину)
tail_surf = pygame.Surface((220, 90), pygame.SRCALPHA)
ellipse(tail_surf, CAT_COLOR, (0, 10, 210, 55))
ellipse(tail_surf, CAT_OUTLINE, (0, 10, 210, 55), 1)
tail_rot = pygame.transform.rotate(tail_surf, -18)
screen.blit(tail_rot, (320, 370))

# 4. Туловище кота
ellipse(screen, CAT_COLOR, (110, 345, 290, 130))
ellipse(screen, CAT_OUTLINE, (110, 345, 290, 130), 1)

# 5. Задняя лапа и бедро
circle(screen, CAT_COLOR, (365, 435), 42)
circle(screen, CAT_OUTLINE, (365, 435), 42, 1)
ellipse(screen, CAT_COLOR, (380, 455, 28, 65))
ellipse(screen, CAT_OUTLINE, (380, 455, 28, 65), 1)

# 6. Передние лапы
ellipse(screen, CAT_COLOR, (75, 425, 65, 32))
ellipse(screen, CAT_OUTLINE, (75, 425, 65, 32), 1)
ellipse(screen, CAT_COLOR, (130, 445, 75, 35))
ellipse(screen, CAT_OUTLINE, (130, 445, 75, 35), 1)

# 7. Голова кота
ellipse(screen, CAT_COLOR, (75, 355, 115, 95))
ellipse(screen, CAT_OUTLINE, (75, 355, 115, 95), 1)

# 8. Уши
polygon(screen, CAT_COLOR, [(82, 375), (72, 338), (105, 360)])
polygon(screen, CAT_OUTLINE, [(82, 375), (72, 338), (105, 360)], 1)
polygon(screen, EAR_PINK, [(83, 371), (76, 344), (100, 361)])

polygon(screen, CAT_COLOR, [(155, 360), (185, 338), (178, 375)])
polygon(screen, CAT_OUTLINE, [(155, 360), (185, 338), (178, 375)], 1)
polygon(screen, EAR_PINK, [(159, 361), (180, 344), (175, 371)])

# 9. Зелёные глаза со зрачками и бликами
for eye_x in (110, 155):
    circle(screen, EYE_GREEN, (eye_x, 398), 16)
    circle(screen, CAT_OUTLINE, (eye_x, 398), 16, 1)
    ellipse(screen, (0, 0, 0), (eye_x - 3, 384, 6, 28))
    ellipse(screen, (255, 255, 255), (eye_x - 8, 388, 5, 11))

# 10. Нос, рот и усы
polygon(screen, EAR_PINK, [(128, 416), (138, 416), (133, 422)])
polygon(screen, CAT_OUTLINE, [(128, 416), (138, 416), (133, 422)], 1)
line(screen, CAT_OUTLINE, (133, 422), (133, 430), 1)
arc(screen, CAT_OUTLINE, (121, 424, 12, 10), 3.14, 6.28, 1)
arc(screen, CAT_OUTLINE, (133, 424, 12, 10), 3.14, 6.28, 1)

# Усы слева и справа
for dy, shift in [(-4, -5), (0, 0), (4, 5)]:
    line(screen, CAT_OUTLINE, (105, 422 + dy), (60, 418 + shift), 1)
    line(screen, CAT_OUTLINE, (160, 422 + dy), (205, 418 + shift), 1)

# 11. Серый клубок ниток и волнистая нить
circle(screen, YARN_GRAY, (315, 570), 42)
circle(screen, (50, 50, 50), (315, 570), 42, 1)
arc(screen, (50, 50, 50), (285, 540, 55, 55), 0.4, 2.5, 1)
arc(screen, (50, 50, 50), (295, 550, 50, 50), 3.2, 5.5, 1)
arc(screen, (50, 50, 50), (280, 555, 45, 40), 1.0, 3.8, 1)

# Ниточка от клубка влево
line(screen, YARN_GRAY, (275, 585), (245, 592), 2)
line(screen, YARN_GRAY, (245, 592), (215, 586), 2)
line(screen, YARN_GRAY, (215, 586), (185, 595), 2)

pygame.display.update()
clock = pygame.time.Clock()
finished = False

while not finished:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            finished = True

pygame.quit()


