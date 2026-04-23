#!/usr/bin/env python3
import sys
import json
from datetime import datetime
import subprocess

def descargar_videos_canal(url_canal, archivo_salida="videos.json"):
    """
    Descarga todos los links de videos de un canal de YouTube.

    Args:
        url_canal: URL del canal de YouTube
        archivo_salida: Archivo donde guardar los links
    """

    # Comando yt-dlp para extraer todos los videos del canal
    comando = [
        "yt-dlp",
        "--flat-playlist",
        "-j",  # JSON output
        "--no-warnings",
        url_canal
    ]

    try:
        print(f"📥 Descargando videos del canal: {url_canal}")
        resultado = subprocess.run(comando, capture_output=True, text=True, check=True)

        videos = []
        for linea in resultado.stdout.strip().split('\n'):
            if linea.strip():
                video = json.loads(linea)
                videos.append({
                    'titulo': video.get('title', 'Sin título'),
                    'id': video.get('id', ''),
                    'url': f"https://www.youtube.com/watch?v={video.get('id', '')}",
                    'duracion': video.get('duration', 'N/A'),
                    'fecha': video.get('upload_date', 'N/A')
                })

        # Guardar como JSON
        with open(archivo_salida, 'w', encoding='utf-8') as f:
            json.dump(videos, f, indent=2, ensure_ascii=False)

        # También crear un archivo TXT simple con solo los links
        archivo_txt = archivo_salida.replace('.json', '.txt')
        with open(archivo_txt, 'w', encoding='utf-8') as f:
            for video in videos:
                f.write(f"{video['url']}\n")

        print(f"\n✅ ¡Descarga completada!")
        print(f"📊 Total de videos encontrados: {len(videos)}")
        print(f"💾 JSON guardado en: {archivo_salida}")
        print(f"💾 TXT guardado en: {archivo_txt}")

    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e.stderr}")
        print("Asegúrate de que yt-dlp está instalado: pip install yt-dlp")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python descargar_canal.py <URL_DEL_CANAL> [nombre_archivo.json]")
        print("\nEjemplos:")
        print("  python descargar_canal.py https://www.youtube.com/c/MiCanal")
        print("  python descargar_canal.py https://www.youtube.com/@usuario/videos mis_videos.json")
        sys.exit(1)

    url = sys.argv[1]
    archivo = sys.argv[2] if len(sys.argv) > 2 else "videos.json"

    descargar_videos_canal(url, archivo)
