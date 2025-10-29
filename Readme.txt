Python 3.13.9.

Instalar paquetes:
pip install -r requirements.txt

Grabar una jugada:
python pacman.py -r

Los nombres de los archivos generados deben estar en el fichero 'replayFilenames.txt'.
python generar_replay_list.py

Extraer features de jugadas grabadas:
python pacman_extraeFeatures.py

Crear y entrenar al modelo
entrenamiento.ipynb

Hacer jugar al agente / modelo
python pacman.py -p my_ML_Agent

-- Agentes Implementados --
`ReflexAgent`: Agente reactivo
`MinimaxAgent`: Búsqueda adversarial
`GreedyAgent`: Estrategia codiciosa
`my_ML_Agent`: Agente de Machine Learning

Anotaciones:
iaunsmAgents.py:
78-83 comentado 