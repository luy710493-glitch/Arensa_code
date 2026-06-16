from core.tank import Tank
from core.action import Action

#Criação da classe Tanque
class Tanque_andrey (Tank):
    def __init__(self):
        super().__init__(nome = "x<A>x", cor = (0, 78 ,255))
    def programar(self):
        
       
       
        self.patrulhar([
            Action.MOVER_SEGURO(200),
            Action.VARREDURA_RADAR(180),
            Action.GIRAR_ALEATORIO 
           
            
        ])

        self.inimigo_encontrado([
            #Action.PERSEGUIR(100),
            Action.MIRAR,
            Action.ATIRAR_CERTEIRO
           

        
        ])
        self.recebendo_ataque([
            
            
            
            Action.MIRAR,
            Action.ATIRAR_CERTEIRO
            
            
            
        ])
        self.fugir([
            
            
            Action.MIRAR,
            Action.ATIRAR_CERTEIRO
 
            
        ])

    