# Arquitectura del Sistema — YouTube Links

## Visión general

Sistema de línea de comandos que extrae y almacena los enlaces de todos los videos públicos de un canal de YouTube, sin descargar contenido multimedia. Funciona completamente en local, sin API keys ni autenticación.

```
Usuario
  │
  ▼
Script Python (descargar_canal.py / youtube_channel_links.py)
  │
  ▼
yt-dlp (CLI externo) ──► YouTube (lectura pública)
  │
  ▼
Archivos de salida (.json + .txt)
```

---

## Componentes

### 1. Scripts de entrada

| Archivo | Propósito | Salida |
|---|---|---|
| `descargar_canal.py` | Script principal. Recibe URL + nombre de archivo | `.json` (metadatos completos) + `.txt` (solo URLs) |
| `youtube_channel_links.py` | Script alternativo simplificado | `.txt` (solo URLs) |

Ambos reciben la URL del canal como argumento de línea de comandos y delegan la extracción a `yt-dlp` vía `subprocess.run()`.

### 2. Dependencia externa: yt-dlp

`yt-dlp` es la única dependencia del sistema. Se invoca con los flags:

- `--flat-playlist` — lista el contenido sin descargar archivos de video
- `-j` — salida en JSON por línea (`descargar_canal.py`)
- `--print %(url)s` — imprime solo URLs (`youtube_channel_links.py`)
- `--no-warnings` — suprime advertencias no críticas

### 3. Formatos de salida

**JSON** — contiene metadatos completos por video:
```json
{
  "titulo": "Título del video",
  "id": "dQw4w9WgXcQ",
  "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
  "duracion": 1200,
  "fecha": "20240315"
}
```

**TXT** — una URL por línea, para uso directo en otras herramientas:
```
https://www.youtube.com/watch?v=dQw4w9WgXcQ
https://www.youtube.com/watch?v=abc123def45
```

---

## Flujo de ejecución

```
1. Recibir URL del canal
       │
2. Validar que sea URL de YouTube
       │
3. Llamar a yt-dlp con --flat-playlist
       │
4. Parsear salida línea por línea (JSON o URL)
       │
5. Escribir archivo .json con metadatos
       │
6. Escribir archivo .txt con URLs planas
```

---

## Datos recopilados

| Canal | Archivo | Videos |
|---|---|---|
| Alex Hormozi | `alex_hormozi_full.json` | 498 |
| Iman Gadzhi | `iman_gadzhi.json` | 475 |
| Y Combinator | `ycombinator.json` | 594 |
| Russell Brunson | `russell_brunson.json` | 322 |
| Jaime Higuera | `jaime_higuera.json` | 119 |

---

## Dependencias

| Herramienta | Versión mínima | Instalación |
|---|---|---|
| Python | 3.7+ | [python.org](https://www.python.org) |
| yt-dlp | 2024.1.0+ | `pip install -r requirements.txt` |

---

## Limitaciones

- Solo funciona con canales y videos **públicos**
- No descarga contenido multimedia, solo metadatos y URLs
- El rendimiento depende de la velocidad de red y el tamaño del canal (~1 min por cada 200 videos aprox.)
- No gestiona paginación manualmente; `yt-dlp` lo resuelve internamente
