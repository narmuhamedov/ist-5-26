import pygame
import random

# инициализация
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Моя первая игра')
clock = pygame.time.Clock()

player_x, player_y = 375, 275
speed = 5

# монетки
coin_x = random.randint(0, 770)
coin_y = random.randint(0, 570)
score = 0
font = pygame.font.SysFont('arial', 30)
big_font = pygame.font.SysFont('arial', 60)   # ИЗМЕНЕНИЕ: добавили big_font

# враг
enemy_x, enemy_y = 50, 50
enemy_speed = 2.5
game_over = False

# Игровой цикл и привязка клавиш
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
            player_x, player_y = 375, 275
            enemy_x, enemy_y = 50, 50
            coin_x = random.randint(0, 770)
            coin_y = random.randint(0, 570)
            score = 0
            game_over = False

    # rect'ы считаем заранее, чтобы использовать и в движении, и в отрисовке
    player_rect = pygame.Rect(player_x, player_y, 50, 50)
    coin_rect = pygame.Rect(coin_x, coin_y, 30, 30)
    enemy_rect = pygame.Rect(enemy_x, enemy_y, 40, 40)

    # ИЗМЕНЕНИЕ: вся игровая логика выполняется только пока игра не окончена
    if not game_over:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player_x -= speed
        if keys[pygame.K_RIGHT]:
            player_x += speed
        if keys[pygame.K_UP]:
            player_y -= speed
        if keys[pygame.K_DOWN]:
            player_y += speed

        # граница касания экрана
        player_x = max(0, min(750, player_x))
        player_y = max(0, min(550, player_y))

        # обновляем player_rect после движения игрока
        player_rect = pygame.Rect(player_x, player_y, 50, 50)

        # Враг двигается в нашу сторону
        if enemy_x < player_x:
            enemy_x += enemy_speed
        elif enemy_x > player_x:
            enemy_x -= enemy_speed

        if enemy_y < player_y:
            enemy_y += enemy_speed
        elif enemy_y > player_y:
            enemy_y -= enemy_speed

        # обновляем enemy_rect после движения врага
        enemy_rect = pygame.Rect(enemy_x, enemy_y, 40, 40)

        # проверка касания игрока к монеткам
        if player_rect.colliderect(coin_rect):
            score += 1
            coin_x = random.randint(0, 770)
            coin_y = random.randint(0, 570)
            coin_rect = pygame.Rect(coin_x, coin_y, 30, 30)

        # касание с врагом — проигрыш
        if player_rect.colliderect(enemy_rect):
            game_over = True

    # отрисовка кадров
    screen.fill((30, 30, 30))  # фон
    pygame.draw.rect(screen, (0, 200, 100), (player_x, player_y, 50, 50))  # игрок
    pygame.draw.rect(screen, (255, 215, 0), (coin_x, coin_y, 30, 30))      # монетка
    pygame.draw.rect(screen, (200, 50, 50), (enemy_x, enemy_y, 40, 40))    # ИЗМЕНЕНИЕ: рисуем врага

    # отрисовка счета
    text = font.render(f'Очки: {score}', True, (255, 255, 255))
    screen.blit(text, (15, 15))

    if game_over:
        over_text = big_font.render('Вас поймали', True, (220, 50, 50))
        restart_text = font.render('Нажмите на R чтобы начать сначала', True, (255, 255, 255))
        screen.blit(over_text, over_text.get_rect(center=(400, 270)))
        screen.blit(restart_text, restart_text.get_rect(center=(400, 325)))

    pygame.display.flip()  # обновление экрана
    clock.tick(60)

pygame.quit()