import pygame
import random
import math

#Inicializar Pygame
pygame.init()
pygame.mixer.init()

# Crear la pantalla
pantalla = pygame.display.set_mode((800, 600))

#Sonidos
pygame.mixer.music.load("MusicaFondo.mp3")
pygame.mixer.music.play(-1)

#Titulo e Icono
pygame.display.set_caption("Invasion Espacial")
icono = pygame.image.load("ovni.png")
pygame.display.set_icon(icono)
fondo = pygame.image.load("Fondo.jpg")

#Jugador variables
img_jugador = pygame.image.load("cohete.png")
posicion_x_jugador = 368
posicion_y_jugador = 536
posicion_x_jugador_cambio = 0
posicion_y_jugador_cambio = 0

#Puntaje variable
puntaje = 0
fuente = pygame.font.Font("freesansbold.ttf", 32)
texto_x = 10
texto_y = 10

#Funcion mostrar puntaje
def mostar_puntaje(x,y):
    texto = fuente.render(f"Puntaje : {puntaje}", True, (255,255,255))
    pantalla.blit(texto, (x, y))

#Texto final
fuente_final = pygame.font.Font("freesansbold.ttf",40)

#Funcion que muestre el texto final
def texto_final():
    mi_fuente_final = fuente_final.render("GAME OVER ", True, (255,255,255))
    pantalla.blit(mi_fuente_final, (270,300))

#Bala variables
img_bala = pygame.image.load("bala.png")
posicion_x_bala = posicion_x_jugador + 64
posicion_y_bala = posicion_y_jugador + 64
posicion_y_bala_cambio = -2
bala_visible = False

#Enemigo variables
img_enemigo = []
posicion_x_enemigo = []
posicion_y_enemigo = []
posicion_x_enemigo_cambio = []
posicion_y_enemigo_cambio = []
cantidad_enemigos = 8
for e in range(cantidad_enemigos):
    img_enemigo.append(pygame.image.load("enemigo.png"))
    posicion_x_enemigo.append(random.randint(0, 736))
    posicion_y_enemigo.append(random.randint(2,200))
    posicion_x_enemigo_cambio.append(1)
    posicion_y_enemigo_cambio.append(40)


#Funcion enemigo
def enemigo(x,y,img_enemigo):
    pantalla.blit(img_enemigo,(x,y))

#Funcion jugador
def jugador(x,y):
    pantalla.blit(img_jugador,(x,y)) 

#Funcion bala
def bala(x,y):
    global bala_visible
    bala_visible = True
    pantalla.blit(img_bala,(x + 16,y +32))

#Funcion para detectar colision
def hay_colision(x_1,y_1,x_2,y_2):
    distancia = math.sqrt(math.pow(x_1 - x_2,2) + math.pow(y_1 - y_2,2))
    if distancia <= 32:
        return True
    else:
        return False
    

reloj = pygame.time.Clock()

#LOOP DEL JUGO
se_ejecuta = True
while se_ejecuta:  #ESTE WHILE VA ACTUALIZANDO LO QUE PASA EN LA PANTALLA
    #Fondo de juego
    pantalla.blit(fondo, (0,0))

    #Control de FPS a 60
    #reloj.tick(60)

    #Iterar evento
    for evento in pygame.event.get():
        
        #Evento cerrar
        if evento.type == pygame.QUIT:
            se_ejecuta = False
            
        #Evento presionar flechas
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                posicion_x_jugador_cambio = -1
            elif evento.key == pygame.K_RIGHT :
                posicion_x_jugador_cambio = 1
            elif evento.key == pygame.K_DOWN:
                posicion_y_jugador_cambio = 1
            elif evento.key == pygame.K_UP:
                posicion_y_jugador_cambio = -1
            
            #Evento de disparar bala
            if evento.key == pygame.K_SPACE:
                sonido_bala = pygame.mixer.Sound("disparo.mp3")
                sonido_bala.play()
                bala_visible = True
                
                
        #Evento soltar flechas       
        if evento.type == pygame.KEYUP:
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                posicion_x_jugador_cambio = 0
            elif evento.key == pygame.K_UP or evento.key == pygame.K_DOWN:
                posicion_y_jugador_cambio = 0    
                
    #modificacion de variables de posicion de jugador
    posicion_x_jugador += posicion_x_jugador_cambio
    posicion_y_jugador += posicion_y_jugador_cambio
    
    
    #Mantener dentro de la pantalla a jugador
    if posicion_x_jugador <= 0:
        posicion_x_jugador = 0
    elif posicion_x_jugador >=736:
        posicion_x_jugador = 736
           
    if posicion_y_jugador <= 2:
        posicion_y_jugador = 2
    elif posicion_y_jugador >= 534:
        posicion_y_jugador = 534
    
    #Restaurar bala en caso de que se vaya de la pantalla
    if bala_visible and not (posicion_y_bala <= -64):
        posicion_y_bala += posicion_y_bala_cambio
        bala(posicion_x_bala,posicion_y_bala)
    else:
        bala_visible = False
        posicion_x_bala = posicion_x_jugador
        posicion_y_bala = posicion_y_jugador
    
    
    for e in range(cantidad_enemigos):    
        
        #modificacion de variable de posicion de enemigo
        posicion_x_enemigo[e] += posicion_x_enemigo_cambio[e]
        
        #Mantener dentro de la pantalla a enemigo
        if posicion_x_enemigo[e] <= 0:
            posicion_x_enemigo_cambio[e] = 0.5
            posicion_y_enemigo[e] += posicion_y_enemigo_cambio[e]
        elif posicion_x_enemigo[e] >= 736:
            posicion_x_enemigo_cambio[e] = -0.5
            posicion_y_enemigo[e] += posicion_y_enemigo_cambio[e]
    
        #Verificar colision
        colision_bala = hay_colision(posicion_x_enemigo[e],posicion_y_enemigo[e],posicion_x_bala, posicion_y_bala)
        if colision_bala and bala_visible:
            sonido_colision = pygame.mixer.Sound("Golpe.mp3")
            sonido_colision.play()
            bala_visible = False
            posicion_y_bala = posicion_y_jugador
            posicion_x_bala = posicion_x_jugador
            puntaje += 1
            posicion_x_enemigo[e] = random.randint(0, 736)
            posicion_y_enemigo[e] = random.randint(2,200)
        
        #Vida del jugador
        colision_jugador = hay_colision(posicion_x_enemigo[e],posicion_y_enemigo[e], posicion_x_jugador, posicion_y_jugador)
        if colision_jugador or posicion_y_enemigo[e] >= 536:
            for e in range(cantidad_enemigos):
                posicion_y_enemigo[e] = 1000
            texto_final()
            break
        
        # Modificacion de posicion enemigos
        enemigo(posicion_x_enemigo[e], posicion_y_enemigo[e],img_enemigo[e])
        
    #Modificacion de posicion jugador
    jugador(posicion_x_jugador,posicion_y_jugador)

    #Mostramos el puntaje
    mostar_puntaje(texto_x, texto_y)

    #Actualizar pantalla
    pygame.display.update() 

