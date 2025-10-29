import os

# Ruta de la carpeta donde están los archivos de replay
replay_folder = "juego/replayFolder"
# Ruta del archivo de salida
output_file = "juego/replayFilenames.txt"

# Listar todos los archivos en la carpeta
archivos = sorted(os.listdir(replay_folder))

# Filtrar solo archivos (no carpetas)
archivos = [f for f in archivos if os.path.isfile(os.path.join(replay_folder, f))]

# Escribir cada nombre con el formato requerido
with open(output_file, "w", encoding="utf-8") as f:
    for archivo in archivos:
        f.write(f"--replay={archivo}\n")

print(f"✅ Archivo '{output_file}' generado con {len(archivos)} nombres.")
