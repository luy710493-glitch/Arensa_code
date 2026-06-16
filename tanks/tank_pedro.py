from core.tank import Tank
from core.action import Action

class Andarilho(Tank):
    def __init__(self):
        super().__init__(nome="Pedroca", cor=(200, 200, 30))

    def programar(self):

        self.configurar_gatilhos( vida=10, municao=2, alerta=1.5)
        # Patrulhar: anda 150px, gira 90 para a esquerda (patrulha em quadrado)
        self.patrulhar([
            Action.VARREDURA_RADAR(180),
            
            Action.MOVER_FRENTE(100),
          
            
        ])
        
        # Inimigo encontrado: persegue 50px, mira no inimigo e atira (loop)
        self.inimigo_encontrado([
            Action.PERSEGUIR(10),
            Action.MIRAR,
            Action.ATIRAR_MEDIA,
          
            
            

        ])
        
        # Recebendo ataque: gira 90 e foge 100px
        self.recebendo_ataque([
            
            Action.MIRAR,
            Action.ATIRAR_MEDIA,
            Action.ATIRAR_FRACA,
            Action.ATIRAR_FORTE,
            
            
        ])
        
        # Fugir: daocio 80px e gira 90 (foge em zigue-zague)
        self.fugir([
            Action.MOVER_TRAS(50),
            Action.GIRAR_DIREITA(60),
            Action.MOVER_FRENTE(70),
            Action.MIRAR,
            Action.ATIRAR_FRACA,
          
        ])