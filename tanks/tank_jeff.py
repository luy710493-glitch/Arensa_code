from core.tank import Tank
from core.action import Action

class jeff(Tank):
    def __init__(self):
        super().__init__(nome="jeff", cor=(200, 200, 30))

    def programar(self):

        self.configurar_gatilhos( vida=10, municao=1, alerta=1)
        
        self.patrulhar([

            Action.MOVER_SEGURO(55),
            Action.MOVER_FRENTE (90),
            Action.VARREDURA_RADAR(260),
            Action.GIRAR_ALEATORIO(60)
            
        ])
        
        self.inimigo_encontrado([
            Action.MIRAR,
            Action.ATIRAR_FRACA,
            Action.ATIRAR,
            Action.ATIRAR_FORTE
            
            
        ])
        
        # Recebendo ataque: gira 90 e foge 100px
        self.recebendo_ataque([
        Action.MIRAR,
        Action.ATIRAR_FORTE,
        Action.ATIRAR_FRACA,
        Action.ATIRAR_FORTE,
        Action.ATIRAR_CERTEIRO
        ])
        
        # Fugir: daocio 80px e gira 90 (foge em zigue-zague)
        self.fugir([
            Action.MIRAR,
            Action.ATIRAR_CERTEIRO,
            Action.MOVER_TRAS(100),
            Action.MANTER_DISTANCIA(200)
        ])