#########################################################################
# CURSO 25-25
# PRACTICA 1 DE SISTEMAS INTELIGENTES: RESOLUCION DE SUDOKUS
#########################################################################   

import pygame
import copy
from tablero import *
from pygame.locals import *
import sys

from backtracking import Backtracking
from fordwardchecking import ForwardChecking
from AC3 import AC3

GREY=(220,220,220)
NEGRO=(10,10,10)
GRIS_ACTIVO=(245,245,245)
GRIS_NORMAL=(169,169,169)
BLANCO=(255, 255, 255)

MARGEN=5
MARGEN_DERECHO=125
TAM=60
N=9
VACIA='0'

def pulsaBoton(pos, boton):
    if boton.collidepoint(pos[0], pos[1]):    
        return True
    else:
        return False

def pintarBoton(screen, fuenteBot, boton, mensaje):
    if boton.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, GRIS_ACTIVO, boton, 0)        
    else:
        pygame.draw.rect(screen, GRIS_NORMAL, boton, 0)
        
    texto=fuenteBot.render(mensaje, True, NEGRO)
    screen.blit(texto, (boton.x+(boton.width-texto.get_width())/2, boton.y+(boton.height-texto.get_height())/2))         

def pintarTablero(screen, fuenteSud, tablero, copTab):
    pygame.draw.rect(screen, GREY, [0, 0, N*(TAM+MARGEN)+MARGEN, N*(TAM+MARGEN)+MARGEN],0)
    for fil in range(9):
        for col in range(9):
            if tablero is None or tablero.getCelda(fil, col)==VACIA :
                pygame.draw.rect(screen, BLANCO, [(TAM+MARGEN)*col+MARGEN, (TAM+MARGEN)*fil+MARGEN, TAM, TAM], 0)            
            else:
                pygame.draw.rect(screen, BLANCO, [(TAM+MARGEN)*col+MARGEN, (TAM+MARGEN)*fil+MARGEN, TAM, TAM], 0)
                if tablero.getCelda(fil, col)==copTab.getCelda(fil, col):
                    color=NEGRO
                else:
                    color=GRIS_NORMAL                 
                texto= fuenteSud.render(tablero.getCelda(fil, col), True, color)            
                screen.blit(texto, [(TAM+MARGEN)*col+MARGEN+15, (TAM+MARGEN)*fil+MARGEN+5])
    
    pygame.draw.line(screen, GRIS_NORMAL, (MARGEN, 3*(TAM+MARGEN)+2), (9*(TAM+MARGEN),3*(TAM+MARGEN)+2), 5)
    pygame.draw.line(screen, GRIS_NORMAL, (MARGEN, 6*(TAM+MARGEN)+2), (9*(TAM+MARGEN),6*(TAM+MARGEN)+2), 5)    
    pygame.draw.line(screen, GRIS_NORMAL, (3*(TAM+MARGEN)+2,MARGEN), (3*(TAM+MARGEN)+2,9*(TAM+MARGEN)), 5)
    pygame.draw.line(screen, GRIS_NORMAL, (6*(TAM+MARGEN)+2, MARGEN), (6*(TAM+MARGEN)+2,9*(TAM+MARGEN)), 5)
    pygame.draw.rect(screen, GRIS_NORMAL, [MARGEN, MARGEN, N*(TAM+MARGEN), N*(TAM+MARGEN)],5)

def main():    
    
    pygame.init()
    reloj=pygame.time.Clock()
    
    if len(sys.argv)==1:
        file='m4.txt'
    else:
        file=sys.argv[-1]
    
    anchoVentana=N*(TAM+MARGEN)+MARGEN_DERECHO
    altoVentana= N*(TAM+MARGEN)+2*MARGEN    
    dimension=[anchoVentana,altoVentana]
    screen=pygame.display.set_mode(dimension) 
    pygame.display.set_caption("Practica 1: Sudoku") 
    
    fuenteBot=pygame.font.Font(None, 30)
    fuenteSud= pygame.font.Font(None, 70)
    
    botLoad=pygame.Rect(anchoVentana-95, 75, 70, 50)    
    botBK=pygame.Rect(anchoVentana-95, 203, 70, 50)
    botFC=pygame.Rect(anchoVentana-95, 333, 70, 50)
    botAC3=pygame.Rect(anchoVentana-95, 463, 70, 50)
    
    game_over=False
    tablero=None
    copTab=None
    AnteriorAC3=False
    
    
    while not game_over:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:               
                game_over=True
            if event.type==pygame.MOUSEBUTTONUP:                
                pos=pygame.mouse.get_pos()
                if pulsaBoton(pos, botLoad):                                      
                    tablero=Tablero(file)
                    copTab=copy.deepcopy(tablero)                                    
                if pulsaBoton(pos, botBK):                    
                    if tablero is None:
                        print('Hay que cargar un sudoku')
                    else:
                        print("BK")
                        if not AnteriorAC3:
                            tablero=Tablero(file)
                            copTab=copy.deepcopy(tablero)
                        else:
                            print("Usando dominios filtrados por AC3")
                            AnteriorAC3=False

                        solverBk = Backtracking()
                        resultado = solverBk.ejecutar(tablero)
                        resumenBk = solverBk.resumen()
                        print("[Nodos:", resumenBk["ContadorRecursiones"],"] [Retrocesos:", resumenBk["ContadorAsignaciones"], "] [Tiempo:", resumenBk["TiempoSegundos"],"]")
                        if resultado:
                            copTab = copy.deepcopy(tablero)
                        else:
                            print("Sin solución")
                elif pulsaBoton(pos, botFC):                    
                    if tablero is None:
                        print('Hay que cargar un sudoku')
                    else:
                        print("FC")

                        if not AnteriorAC3:
                            tablero=Tablero(file)
                            copTab=copy.deepcopy(tablero)
                        else:
                            print("Usando dominios filtrados por AC3")
                            AnteriorAC3=False
                        
                        solverFc = ForwardChecking()
                        resultado = solverFc.ejecutar(tablero)
                        resumen = solverFc.resumen()
                        print(f"[Nodos: {resumen['ContadorRecursiones']}][Retrocesos: {resumen['ContadorAsignaciones']}][Tiempo: {resumen['TiempoSegundos']:.3f}s]")
                        if resultado:
                            copTab = copy.deepcopy(tablero)
                        else:
                            print("Sin solución")
                elif pulsaBoton(pos, botAC3):
                    if tablero is None:
                        print('Hay que cargar un sudoku')
                    else:
                        tablero=Tablero(file)
                        copTab=copy.deepcopy(tablero)
                        print("AC3")
                        solverAc3 = AC3()
                        resultadoAc3 = solverAc3.ejecutar(tablero)
                        resumenAc3 = solverAc3.resumen()
                        print(f"[Nodos: {resumenAc3['ContadorRecursiones']}][Eliminaciones: {resumenAc3['ContadorAsignaciones']}][Tiempo: {resumenAc3['TiempoSegundos']:.3f}s]")
                        if resultadoAc3:
                            AnteriorAC3 = True
                            copTab = copy.deepcopy(tablero)
                        else:
                            AnteriorAC3 = False
                            print("Sin solución")
               
        screen.fill(GREY)
        pintarTablero(screen, fuenteSud, tablero, copTab)                   
        pintarBoton(screen, fuenteBot, botLoad, "Load")
        pintarBoton(screen, fuenteBot, botBK, "BK")
        pintarBoton(screen, fuenteBot, botFC, "FC")
        pintarBoton(screen, fuenteBot, botAC3, "AC3")        
        pygame.display.flip()
        reloj.tick(40)
        if game_over==True:
            pygame.time.delay(500)
    
    pygame.quit()
 
if __name__=="__main__":
    main()
