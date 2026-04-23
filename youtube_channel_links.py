#!/usr/bin/env python3
"""
Script para extraer todos los enlaces de videos de un canal de YouTube.
Uso: python youtube_channel_links.py <URL_DEL_CANAL>
"""

import sys
import subprocess
import json
import re
from pathlib import Path


def obtener_links_canal(url_canal: str) -> list[str]:
    """
    Extrae todos los URLs de videos de un canal de YouTube usando yt-dlp.
    """
    print(f"🔍 Extrayendo videos del canal: {url_canal}")
    
    # Comando para obtener solo los URLs de los videos del canal
    cmd = [
        "yt-dlp",
        "--flat-playlist",  # No descargar, solo listar
        "--print", "%(url)s",  # Imprimir solo URLs
        "--no-download",  # No descargar videos
        url_canal
    ]
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        
        # Filtrar solo URLs de YouTube válidas
        videos = []
        for line in result.stdout.strip().split('\n'):
            line = line.strip()
            if line and 'youtube.com' in line.lower() or 'youtu.be' in line.lower():
                videos.append(line)
        
        return videos
    
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al ejecutar yt-dlp: {e.stderr}")
        return []
    except FileNotFoundError:
        print("❌ Error: yt-dlp no está instalado.")
        print("📦 Instala con: pip install yt-dlp")
        return []


def guardar_links(videos: list[str], archivo_salida: str) -> None:
    """
    Guarda los links en un archivo de texto.
    """
    with open(archivo_salida, 'w', encoding='utf-8') as f:
        for video in videos:
            f.write(video + '\n')
    
    print(f"✅ {len(videos)} links guardados en: {archivo_salida}")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        print("\nEjemplo de uso:")
        print("  python youtube_channel_links.py https://www.youtube.com/@canal")
        print("  python youtube_channel_links.py https://www.youtube.com/c/canal/videos")
        print("  python youtube_channel_links.py https://www.youtube.com/channel/UCxxxx")
        sys.exit(1)
    
    url_canal = sys.argv[1]
    
    # Validar que sea una URL de YouTube
    if 'youtube.com' not in url_canal and 'youtu.be' not in url_canal:
        print("❌ Error: La URL debe ser de YouTube")
        sys.exit(1)
    
    # Obtener videos
    videos = obtener_links_canal(url_canal)
    
    if not videos:
        print("❌ No se encontraron videos o hubo un error.")
        sys.exit(1)
    
    # Generar nombre de archivo basado en el nombre del canal
    nombre_archivo = f"videos_{Path(url_canal).stem[:30]}.txt"
    guardar_links(videos, nombre_archivo)
    
    # También mostrar en consola
    print("\n📋 Links encontrados:")
    for i, video in enumerate(videos[:10], 1):
        print(f"  {i}. {video}")
    
    if len(videos) > 10:
        print(f"  ... y {len(videos) - 10} más")


if __name__ == "__main__":
    main()