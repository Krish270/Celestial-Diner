from tkinter import CENTER
import pygame, sys
from pygame.locals import*
import button_file
import random

#Initialises the pygame
pygame.init()
gamep = False
#sets the default game state to main
game_state = "main"
clock = pygame.time.Clock()
clicked = pygame.mouse.get_pressed()
print (clicked)
for event in pygame.event.get():
    if event.type == pygame.QUIT:
        pygame.quit()

width = 900
height = 900
#Caption
pygame.display.set_caption("Celestial Diner")
#Creates the screen
screen = pygame.display.set_mode((width, height))
#Define fonts
font = pygame.font.SysFont ("arialblack", 40)
textfont = pygame.font.SysFont ("arialblack", 30)

#define colour
textc = (255, 255, 255)
colour = (255, 0, 0)

#load background image
bg_image = pygame.image.load('images/pizzarival.png').convert_alpha() # loads the image
bg_image = pygame.transform.scale(bg_image, (900, 900)) #sets the scale of the image

#game images
counter = pygame.image.load('images/kcounter.png').convert_alpha()
counter = pygame.transform.scale(counter, (900, 900))
microwave = pygame.image.load('images/Microwave.png').convert_alpha()
microwave = pygame.transform.scale(microwave, (200, 200))
taco = pygame.image.load('images/taco.png').convert_alpha()
taco = pygame.transform.scale(taco, (100, 100))
chicken = pygame.image.load('images/chicken.png').convert_alpha()
chicken = pygame.transform.scale(chicken, (100, 100))
plate1 = pygame.image.load('images/plate1.png').convert_alpha()
plate1 = pygame.transform.scale(plate1, (100, 100))
waffles = pygame.image.load('images/waffles.png').convert_alpha()
waffles = pygame.transform.scale(waffles, (100, 100))
cashregister = pygame.image.load('images/cashregister.png').convert_alpha()
cashregister = pygame.transform.scale(cashregister, (290, 290))
Grill_img = pygame.image.load('images/Grill.png').convert_alpha()
Grill_img = pygame.transform.scale(Grill_img, (300, 250))
tv_img = pygame.image.load('images/tablet.png').convert_alpha()
tv_img = pygame.transform.scale(tv_img, (300, 200))
oven = pygame.image.load('images/Oven.png').convert_alpha()
oven = pygame.transform.scale(oven, (400, 400))
sink = pygame.image.load('images/sink.png').convert_alpha()
sink = pygame.transform.scale(sink, (320, 320))
meat = pygame.image.load('images/meat.png').convert_alpha()
meat = pygame.transform.scale(meat, (100, 100))
pan = pygame.image.load('images/pan.png').convert_alpha()
pan = pygame.transform.scale(pan, (200, 200))
cookedmeat = pygame.image.load('images/cookedmeat.png').convert_alpha()
cookedmeat = pygame.transform.scale(cookedmeat, (200, 200))
Timer = pygame.image.load('images/Timer.png').convert_alpha()
Timer = pygame.transform.scale(Timer, (150, 50))
Clock_icon = pygame.image.load('images/Clock_Icon.png').convert_alpha()
Clock_icon = pygame.transform.scale(Clock_icon, (50, 40))
#load button images
play_img = pygame.image.load('images/Newgame.png').convert_alpha()
play_img = pygame.transform.scale(play_img, (300, 250)) 
settings_img = pygame.image.load('images/Settings.png').convert_alpha()
settings_img = pygame.transform.scale(settings_img, (300, 250))
Leaderboard_img = pygame.image.load('images/Leaderboard.png').convert_alpha()
Leaderboard_img = pygame.transform.scale(Leaderboard_img, (300, 250))
Credits_img = pygame.image.load('images/Credits.png').convert_alpha()
Credits_img = pygame.transform.scale(Credits_img, (300, 250))
Exit_img = pygame.image.load('images/Exit.png').convert_alpha()
Exit_img = pygame.transform.scale(Exit_img, (300, 250))
Quit_img = pygame.image.load('images/Quit_Game.png').convert_alpha()
Quit_img = pygame.transform.scale(Quit_img, (300, 250))

#Pause game images
Pause_img = pygame.image.load('images/Exitmm.png').convert_alpha()
Pause_img = pygame.transform.scale(Pause_img, (300, 250))
Exitmm_img = pygame.image.load('images/Exitmm.png').convert_alpha()
Exitmm_img = pygame.transform.scale(Exitmm_img, (300, 250))

#main menu images
mm_img = pygame.image.load('images/Spacebackground.png').convert_alpha()
mm_img = pygame.transform.scale(mm_img, (900, 900))
back_button = pygame.image.load('images/backbutton.png').convert_alpha()
back_button = pygame.transform.scale(back_button, (900, 900))
Mainmenu_img = pygame.image.load('images/Mainmenu.png').convert_alpha()
Mainmenu_img = pygame.transform.scale(Mainmenu_img, (300, 250))
Controls_img = pygame.image.load('images/Controls.png').convert_alpha()
Controls_img = pygame.transform.scale(Controls_img, (300, 250))
Video_img = pygame.image.load('images/Video.png').convert_alpha()
Video_img = pygame.transform.scale(Video_img, (300, 250))
Volume_img = pygame.image.load('images/Audio.png').convert_alpha()
Volume_img = pygame.transform.scale(Volume_img, (300, 250))

#button instances
Play_button = button_file.Button(390, 150, play_img, 0.5)
Settings_button = button_file.Button(390, 300, settings_img, 0.5)
Leaderboard_button = button_file.Button(390, 450, Leaderboard_img, 0.5)
Credits_button = button_file.Button(390, 600, Credits_img, 0.5)
Exit_button = button_file.Button(390, 600, Exit_img, 0.5)
Pause_button = button_file.Button(0, 20, Pause_img, 0.3)
Exitmm_button = button_file.Button(390, 100, Exitmm_img, 0.5)
Mainmenu_button = button_file.Button(390, 600, Mainmenu_img, 0.5)
Mainmenu_button2 = button_file.Button(390, 700, Mainmenu_img, 0.5)
Controls_button = button_file.Button(390, 425, Controls_img, 0.5)
Video_button = button_file.Button(390, 250, Video_img, 0.5)
Volume_button = button_file.Button(390, 75, Volume_img, 0.5)
Grill_button = button_file.Button(100, 20, Grill_img, 0.3)
Quit_button = button_file.Button(390, 750, Quit_img, 0.5)

#draws text on the screen
def draw_text (text, font, textc, x, y):
    img = font.render(text, True, textc)
    screen.blit(img, (x, y))

#drag and drop variables
rect = meat.get_rect()
rect.center = width//2, height//2
moving = False
running = True
#Timer
count, level_timer = 120, '120'.rjust(3)
pygame.time.set_timer(pygame.USEREVENT, 1000)
meatcount, meat_timer = 10, '10'.rjust(3)
pygame.time.set_timer(pygame.USEREVENT, 1000)
change_event = pygame.USEREVENT
#Game loop
while running:

    screen.fill((52, 78, 91))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if rect.collidepoint(event.pos):
                moving = True
        #drag
        elif event.type == pygame.MOUSEBUTTONUP:
            moving = False
        elif event.type == pygame.MOUSEMOTION and moving:
            rect.move_ip(event.rel)
        #timer
        elif event.type == pygame.USEREVENT:
            count -=1
            level_timer = str(count).rjust(3) if count > 0 else 'boom!'
        elif event.type == pygame.USEREVENT:
            count-=1
        #meat timer
            meat_timer = str(meatcount).rjust(3) if meatcount > 10 else ''

        #def game_intro():
           # screen.blit(mm_img, (0, 0))
        #displays the introduction to the game
        #intro = False
        #intro_running = True
        #intro_title = textfont.render("WELCOME TO CELESTIAL DINER", False, textc)
        #intro_text1 = textfont.render("The objective of the game is to cook delicious meals", False, textc)
        #intro_text2 = textfont.render("for your customers and earn money for upgrades", False, textc)
        #intro_text3 = textfont.render("The game ends after 2 minutes so make sure to serve", False, textc)
        #intro_text4 = textfont.render("those customers quickly", False, textc)
        #intro_text5 = textfont.render("MOST IMPORTANTLY! HAVE FUN :)", False, textc)
        #screen.blit(intro_title, (200, 100))
        #screen.blit(intro_text1, (20, 200))
        #screen.blit(intro_text2, (20, 250))
        #screen.blit(intro_text3, (20, 400))
        #screen.blit(intro_text4, (20, 450))
        #screen.blit(intro_text5, (20, 500))
        #intro event
        #while intro:
            #for e in pygame.event.get():
                #if e.type == pygame.QUIT:
                    #pygame.quit()
                    #quit()
                #elif event.type == pygame.K_c:
                    #game_state = "main"
        #pygame.display.update()
        #clock.tick(35)
        #checks if game is in main menu
        if game_state == "main":
            screen.blit(mm_img, (0, 0))
            menu_text = font.render("CELESTIAL DINER", True, textc)
            menu_rect = menu_text.get_rect(center=(460, 100))
            screen.blit(menu_text, menu_rect)

            if Play_button.draw(screen):
                game_state = "game"

            elif Settings_button.draw(screen):
                game_state = "options"

            elif Leaderboard_button.draw(screen):
                game_state = "leaderboard"
        
            elif Credits_button.draw(screen):
                game_state = "credits"

            elif Quit_button.draw(screen):
                running = False

    #checks if the "game" window is open
        elif game_state == "game":
            screen.blit(bg_image, (0, 0))
            screen.blit(counter, (0, 600))
            if Pause_button.draw(screen):
                game_state = "main" #allows the user to go back to the main menu
            if Grill_button.draw(screen):
                game_state = "Grill"
            screen.blit(microwave, (0, 600))
            screen.blit(taco, (200, 700))
            screen.blit(taco, (250, 650))
            screen.blit(taco, (290, 700))
            screen.blit(waffles, (0, 590))
            screen.blit(cashregister, (600, 580))
            screen.blit(tv_img, (600, 20))
            #Timer image
            screen.blit(Timer, (370, 0))
            #Clock image
            screen.blit(Clock_icon, (370, 5))
            #Timer blitted onto the screen
            screen.blit(font.render(level_timer, True, (255, 255, 255)), (430, 0))
            pygame.display.flip()
            clock.tick(500)
            #def score(name, score):
                #file = open("leaderboard.txt", "a")
                #file.write("Name: "+n+", Score: "+str(m)+"/n")
                #file.close()
                #return
            
        if game_state == "Grill":
            screen.blit(bg_image, (0, 0))
            if Pause_button.draw(screen):
                game_state = "game"
            screen.blit(counter, (0, 600))
            screen.blit(oven, (250, 600))
            screen.blit(sink, (-40, 600))
            screen.blit(pan, (250, 600))
            screen.blit(meat, rect)
            screen.blit(tv_img, (600, 20))
            screen.blit(Timer, (370, 0))
            screen.blit(Clock_icon, (370, 5))
            pygame.draw.rect(screen, (255, 255, 255), rect, 1)
            pygame.display.update()
            screen.blit(font.render(level_timer, True, (255, 255, 255)), (430, 0))
            pygame.display.flip()
            clock.tick(500)
            class Meat(pygame.sprite.Sprite):
                def __init__(self):
                    super().__init__()
                    self.meat = meat
                    self.rect = self.meat.get_rect()
                    self.cook = cookedmeat
                    self.pan = pan
                    if self.meat.pygame.Rect.collidepoint(100, 100)(self.pan) and meat_timer >=10:
                        self.meat = self.cook
                            
        #Orders_dict = {'Sweet Chicken': 'Chicken, Tomato, Onion'},{'Chilli Hot': 'Beef, beans, fries, pepper'}
        #random_entry = random.choice(Orders_dict)
        #order_text = font.render(random_entry, True, textc)
        #order_rect = order_text.get_rect(center=(460, 100))
        #screen.blit(order_text, order_rect)
        
    #checks if options is clicked and opens its menu
        if game_state == "options":
            screen.blit(mm_img, (0, 0))
            if Controls_button.draw(screen):
                game_state = "keybinds"
            elif Video_button.draw(screen):
                game_state = "Video"
            elif Volume_button.draw(screen):
                game_state = "Volume"
            if Mainmenu_button.draw(screen):
                game_state = "main"

        elif game_state == "keybinds":
            screen.blit(mm_img, (0, 0))
            if Exit_button.draw(screen):
                game_state = "options"
            keybinds_text1 = textfont.render("Left Click: Interact", False, textc)
            keybinds_text2 = textfont.render("P: Pause", False, textc)
            keybinds_text3 = textfont.render("S: Save", False, textc)
            screen.blit(keybinds_text1, (350, 250))
            screen.blit(keybinds_text2, (350, 350))
            screen.blit(keybinds_text3, (350, 450))
    
        elif game_state == "Video":
            screen.blit(mm_img, (0, 0))
            if Exit_button.draw(screen):
                game_state = "options"
            
        elif game_state == "Volume":
            screen.blit(mm_img, (0, 0))
            if Exit_button.draw(screen):
                game_state = "options"

        elif game_state == "leaderboard":
            screen.blit(mm_img, (0, 0))
            if Mainmenu_button.draw(screen):
                game_state = "main"
            
        elif game_state == "credits":
            screen.blit(mm_img, (0, 0))
            if Mainmenu_button2.draw(screen):
                game_state = "main"
            credits_text1 = textfont.render("THANK YOU FOR PLAYING MY GAME!", False, textc)
            credits_text2 = textfont.render("This game was possible thanks to:", False, textc)
            credits_text3 = textfont.render("ME (ofc)", False, textc)
            credits_text4 = textfont.render("Amin", False, textc)
            credits_text5 = textfont.render("Jakub", False, textc)
            credits_text6 = textfont.render("Tharshan", False, textc)
            credits_text7 = textfont.render("Anushka", False, textc)
            screen.blit(credits_text1, (200, 50))
            screen.blit(credits_text2, (200, 100))
            screen.blit(credits_text3, (400, 200))
            screen.blit(credits_text4, (400, 300))
            screen.blit(credits_text5, (400, 400))
            screen.blit(credits_text6, (400, 500))
            screen.blit(credits_text7, (400, 600))
            

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                
        #game_intro()
        pygame.display.update()
        clock.tick(60)  
pygame.quit() 
