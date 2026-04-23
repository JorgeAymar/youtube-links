# 🎥 YouTube Canal Downloader

Un programa Python simple y efectivo para descargar todos los links de videos de un canal de YouTube.

---

## 📋 Tabla de Contenidos

1. [Requisitos previos](#requisitos-previos)
2. [Instalación](#instalación)
3. [Cómo usar](#cómo-usar)
4. [Ejemplos prácticos](#ejemplos-prácticos)
5. [Archivos de salida](#archivos-de-salida)
6. [Preguntas frecuentes](#preguntas-frecuentes)
7. [Solución de problemas](#solución-de-problemas)

---

## 📦 Requisitos previos

Antes de comenzar, asegúrate de tener:

- **Python 3.7 o superior** instalado en tu computadora
  - Para verificar: abre Terminal/CMD y ejecuta:
    ```bash
    python --version
    ```
  - Si no está instalado, descárgalo desde [python.org](https://www.python.org)

- **pip** (gestor de paquetes de Python, generalmente viene con Python)
  - Para verificar: 
    ```bash
    pip --version
    ```

---

## 🚀 Instalación

### Paso 1: Abre la Terminal

**En macOS:**
- Presiona `Cmd + Espacio` y escribe "Terminal"
- O ve a Aplicaciones → Utilidades → Terminal

**En Windows:**
- Presiona `Windows + R`, escribe `cmd` y presiona Enter
- O busca "Símbolo del Sistema"

**En Linux:**
- Presiona `Ctrl + Alt + T`

### Paso 2: Navega a la carpeta del proyecto

```bash
cd Desktop/Youtube-links
```

### Paso 3: Instala las dependencias

```bash
pip install -r requirements.txt
```

**¿Qué hace?** Descarga la librería `yt-dlp` que necesita el programa para funcionar.

> Si ves mensajes de error, intenta con:
> ```bash
> pip3 install -r requirements.txt
> ```

---

## 💻 Cómo usar

### Forma básica:

```bash
python descargar_canal.py "URL_DEL_CANAL"
```

### Con nombre personalizado para el archivo:

```bash
python descargar_canal.py "URL_DEL_CANAL" "mi_archivo.json"
```

### Parámetros:
- **URL_DEL_CANAL**: La URL del canal de YouTube que quieres descargar
- **mi_archivo.json** (opcional): Nombre del archivo de salida. Si no lo especificas, se usa `videos.json`

---

## 📚 Ejemplos prácticos

### Ejemplo 1: Descargar con URL estándar

```bash
python descargar_canal.py "https://www.youtube.com/@MiCanal/videos"
```

**Resultado:**
- ✅ Crea `videos.json` (información completa)
- ✅ Crea `videos.txt` (solo los links)

---

### Ejemplo 2: Descargar con nombre personalizado

```bash
python descargar_canal.py "https://www.youtube.com/@TechChannel" "tech_videos.json"
```

**Resultado:**
- ✅ Crea `tech_videos.json`
- ✅ Crea `tech_videos.txt`

---

### Ejemplo 3: Diferentes tipos de URLs de YouTube

Todas estas URLs funcionan:

```bash
# Formato @usuario (moderno)
python descargar_canal.py "https://www.youtube.com/@micanal"

# Formato /c/ (antiguo)
python descargar_canal.py "https://www.youtube.com/c/MiCanal"

# Formato /user/
python descargar_canal.py "https://www.youtube.com/user/miusuario"

# Con /videos al final
python descargar_canal.py "https://www.youtube.com/@micanal/videos"
```

---

## 📤 Archivos de salida

El programa crea **2 archivos automáticamente**:

### 1. **videos.json** - Formato JSON (información completa)

Contiene todos los detalles de cada video:

```json
[
  {
    "titulo": "Como aprender Python en 2024",
    "id": "dQw4w9WgXcQ",
    "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "duracion": 1200,
    "fecha": "20240315"
  },
  {
    "titulo": "Tutorial avanzado de Django",
    "id": "jNgP_wFpcQ0",
    "url": "https://www.youtube.com/watch?v=jNgP_wFpcQ0",
    "duracion": 2500,
    "fecha": "20240310"
  }
]
```

**Usa este archivo si necesitas:**
- Información de cada video (título, duración)
- Importar a bases de datos
- Procesamiento automático

---

### 2. **videos.txt** - Formato texto simple

Solo contiene los links, uno por línea:

```
https://www.youtube.com/watch?v=dQw4w9WgXcQ
https://www.youtube.com/watch?v=jNgP_wFpcQ0
https://www.youtube.com/watch?v=abc123def45
https://www.youtube.com/watch?v=xyz789uvw12
```

**Usa este archivo si necesitas:**
- Copiar y pegar links rápidamente
- Compartir los links de forma simple
- Importar a herramientas externas

---

## ❓ Preguntas frecuentes

### P: ¿Cuánto tiempo tarda en descargar?

**R:** Depende de cuántos videos tenga el canal:
- Canal con 50 videos: ~30 segundos
- Canal con 500 videos: ~3 minutos
- Canal con 1000+ videos: ~5-10 minutos

### P: ¿Descarga también los videos completos?

**R:** No, solo descarga los **links** (URLs) de los videos, no el contenido de video.

### P: ¿Puedo descargar videos privados o de acceso restringido?

**R:** No. Solo funciona con videos públicos del canal.

### P: ¿Necesito credenciales o API key de YouTube?

**R:** No. El programa no necesita ninguna autenticación.

### P: ¿Puedo usar este programa para otros canales además del mío?

**R:** Sí, funcionará con cualquier canal público de YouTube.

### P: ¿Es legal descargar los links de otros canales?

**R:** Los links son públicos. Descargear los links está permitido. Respeta siempre los términos de servicio de YouTube.

---

## 🐛 Solución de problemas

### Error: `python: command not found`

**Solución:**
- Usa `python3` en lugar de `python`:
  ```bash
  python3 descargar_canal.py "https://www.youtube.com/@MiCanal"
  ```

---

### Error: `yt-dlp: command not found` o `No module named yt_dlp`

**Solución:** Instala las dependencias:
```bash
pip install -r requirements.txt
```

O instala directamente:
```bash
pip install yt-dlp
```

Si aún no funciona, intenta:
```bash
pip3 install --upgrade yt-dlp
```

---

### Error: `No such file or directory`

**Solución:** Asegúrate de:
1. Estar en la carpeta correcta:
   ```bash
   cd Desktop/Youtube-links
   pwd  # En macOS/Linux para verificar
   ```
2. La URL está entre comillas: `"https://..."`

---

### El programa se ejecuta pero no crea archivos

**Posibles causas:**
1. La URL del canal es incorrecta
2. El canal es privado
3. Permiso insuficiente en la carpeta

**Solución:**
- Verifica que la URL sea pública
- Intenta usar una carpeta diferente
- Ejecuta con permisos de administrador

---

### Error: `Invalid URL`

**Solución:** Asegúrate de que:
- La URL comienza con `https://`
- La URL está completa y correcta
- No tiene espacios extra

```bash
# ❌ Incorrecto
python descargar_canal.py https://www.youtube.com/@MiCanal

# ✅ Correcto
python descargar_canal.py "https://www.youtube.com/@MiCanal"
```

---

## 📊 Ejemplo de uso completo paso a paso

### Escenario: Descargar videos de un canal llamado "Python para Todos"

**Paso 1:** Abre Terminal/CMD

**Paso 2:** Ve a la carpeta del proyecto
```bash
cd Desktop/Youtube-links
```

**Paso 3:** Copia la URL del canal desde tu navegador
```
https://www.youtube.com/@pythonparatodos
```

**Paso 4:** Ejecuta el programa
```bash
python descargar_canal.py "https://www.youtube.com/@pythonparatodos"
```

**Paso 5:** Espera a que se complete

**Paso 6:** Verás:
```
📥 Descargando videos del canal: https://www.youtube.com/@pythonparatodos
✅ ¡Descarga completada!
📊 Total de videos encontrados: 145
💾 JSON guardado en: videos.json
💾 TXT guardado en: videos.txt
```

**Paso 7:** Abre los archivos creados:
- `videos.json` en tu editor de texto o editor JSON
- `videos.txt` para ver los links

---

## 💡 Consejos útiles

1. **Renombra los archivos de salida** para diferentes canales:
   ```bash
   python descargar_canal.py "url_canal_1" "canal_tecnologia.json"
   python descargar_canal.py "url_canal_2" "canal_musica.json"
   ```

2. **Abre los archivos generados:**
   - `.json`: Abre con editor de texto o Visual Studio Code
   - `.txt`: Abre con Bloc de notas, TextEdit, etc.

3. **Usa los links en otras herramientas:**
   - Importa el .json en scripts Python
   - Copia los links del .txt a otras aplicaciones
   - Comparte el .txt con otras personas

---

## ⚠️ Notas importantes

- ✅ Respeta los términos de servicio de YouTube
- ✅ No redestribuyas contenido con copyright sin permiso
- ✅ Usa los links solo para propósitos legales
- ✅ El programa se ejecuta completamente en tu computadora (sin conexión a servidores externos)

---

## 📞 Ayuda adicional

Si tienes problemas:

1. Verifica que Python está correctamente instalado:
   ```bash
   python --version
   ```

2. Verifica que yt-dlp está instalado:
   ```bash
   pip list | grep yt-dlp
   ```

3. Actualiza yt-dlp a la versión más reciente:
   ```bash
   pip install --upgrade yt-dlp
   ```

---

**¡Listo para usar! 🚀**

Si tienes dudas, revisa los ejemplos o prueba con un canal pequeño primero.
