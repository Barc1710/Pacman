from game import Directions
from game import Agent
from game import Actions

import random

from pacman_extraeFeatures import obtenerFeatures

#Importando librerías para ML
# requiere haber instalado (sugerencia: usar pip): scipy, numpy, matplotlib, pandas, 
# sklearn, keras, tensorflow

# version de Python
import sys
print('Python: {}'.format(sys.version))
# scipy
import scipy
print('scipy: {}'.format(scipy.__version__))
# numpy
import numpy
print('numpy: {}'.format(numpy.__version__))
# matplotlib
import matplotlib
print('matplotlib: {}'.format(matplotlib.__version__))
# pandas
import pandas
print('pandas: {}'.format(pandas.__version__))
# scikit-learn
import sklearn
print('sklearn: {}'.format(sklearn.__version__))
# keras
import keras
print('keras: {}'.format(keras.__version__))
# pickle
import pickle

# Fin de importación de

class my_ML_Agent(Agent):
    """
    This is a behaviour clonned agent!
    """

    def __init__(self):
        import pickle
        import numpy as np

        # open a file, where you stored the pickled data
        file_modeloCargado = open('modeloEntrenado.p', 'rb')

        # load information from that file
        self.modelo = pickle.load(file_modeloCargado)

        # close the file
        file_modeloCargado.close()

        self.cantAccionesInvalidas = 0
   

    def getAction(self, state):
        features = obtenerFeatures(state).reshape(1,-1)
        accionNum = self.modelo.predict(features)[0]

        # Mapeo correcto de números a acciones
        if accionNum == 0:
            predicted_action = Directions.STOP
        elif accionNum == 1:
            predicted_action = Directions.EAST
        elif accionNum == 2:
            predicted_action = Directions.NORTH
        elif accionNum == 3:
            predicted_action = Directions.WEST
        elif accionNum == 4:
            predicted_action = Directions.SOUTH

        # Validación de acciones legales
        legal_actions = state.getLegalPacmanActions()
        if predicted_action in legal_actions:
            return predicted_action
        else:
            self.cantAccionesInvalidas += 1
            import random
            return random.choice(legal_actions)
        
        # Debug: mostrar información ocasional
        # if hasattr(self, 'step_count'):
        #     self.step_count += 1
        # else:
        #     self.step_count = 1
            
        # if self.step_count <= 10:  # Mostrar debug en los primeros 10 pasos
        #     print(f"Step {self.step_count}: Predicted={predicted_action}, Legal={legal_actions}")
        
        # # Filtrar STOP si hay otras opciones disponibles (evita que Pacman se quede inmóvil)
        # movement_actions = [action for action in legal_actions if action != Directions.STOP]
        
        # if predicted_action in legal_actions:
        #     # Si predice STOP pero hay movimientos disponibles, elegir un movimiento
        #     if predicted_action == Directions.STOP and len(movement_actions) > 0:
        #         # Usar la segunda predicción más probable o un movimiento aleatorio
        #         import random
        #         fallback_action = random.choice(movement_actions)
        #         if self.step_count <= 10:
        #             print(f"Avoiding STOP, using movement: {fallback_action}")
        #         return fallback_action
        #     else:
        #         return predicted_action
        # else:
        #     self.cantAccionesInvalidas += 1
        #     import random
        #     # Preferir movimientos sobre STOP
        #     fallback_actions = movement_actions if len(movement_actions) > 0 else legal_actions
        #     fallback_action = random.choice(fallback_actions)
        #     if self.step_count <= 10:
        #         print(f"Invalid action! Using fallback: {fallback_action}")
        #     return fallback_action
