# 🎵 Plugins para Spotify

**Instalador de un solo clic para Windows que deja tu Spotify de escritorio con plugins y un tema ya puestos.**

Descargas el programa, dejas marcado lo que quieres instalar, pulsas **Instalar plugins**, esperas un par de minutos y listo. Sin comandos, sin PowerShell, sin copiar archivos a mano. Y si más adelante quieres otro plugin, **pegas su enlace de GitHub en la propia aplicación** y se instala solo.

Por debajo usa [Spicetify](https://spicetify.app), la herramienta de código abierto para personalizar Spotify. Este proyecto solo automatiza todo el proceso.

> ⚠️ Proyecto de aficionado, **no afiliado a Spotify ni a Spicetify**. Léete la sección [Avisos importantes](#-avisos-importantes) antes de usarlo.

---

## 📋 Índice

- [¿Qué hace exactamente?](#-qué-hace-exactamente)
- [Requisitos](#-requisitos)
- [Instalación paso a paso](#-instalación-paso-a-paso)
- [Qué se instala](#-qué-se-instala)
- [Si ya tenías tus propios plugins o tema](#-si-ya-tenías-tus-propios-plugins-o-tema)
- [Añadir más plugins o temas](#-añadir-más-plugins-o-temas)
- [Si Spotify se actualiza y desaparece todo](#-si-spotify-se-actualiza-y-desaparece-todo)
- [Problemas frecuentes](#-problemas-frecuentes)
- [Desinstalar](#-desinstalar)
- [Avisos importantes](#-avisos-importantes)
- [Crear el .exe tú mismo](#-crear-el-exe-tú-mismo)
- [Cómo funciona por dentro](#-cómo-funciona-por-dentro)
- [Créditos](#-créditos)
- [Licencia](#-licencia)

---

## ✨ ¿Qué hace exactamente?

1. **Comprueba que tienes Spotify de escritorio** instalado y que hay conexión a internet.
2. **Descarga e instala Spicetify** y su **Marketplace** (una tienda dentro de Spotify para buscar más plugins y temas).
3. **Descarga los plugins y el tema** que hayas dejado marcados en la lista.
4. **Aplica los cambios** en Spotify.
5. **Deja una comprobación automática** que se ejecuta al iniciar sesión en Windows (ver [más abajo](#-si-spotify-se-actualiza-y-desaparece-todo)).

Todo se muestra en una ventana sencilla con una barra de progreso y mensajes en español. Si algo falla, te dice qué ha pasado y te deja pulsar **Reintentar**.

---

## 💻 Requisitos

| Requisito | Detalle |
|---|---|
| Sistema operativo | **Windows** (10 u 11) |
| Spotify | La versión de **escritorio descargada desde [spotify.com](https://www.spotify.com/download/)** |
| Conexión | **Internet** durante la instalación (se descargan los plugins) |
| Espacio | Muy poco (unos pocos MB) |

> ❌ **La versión de Spotify de la Microsoft Store NO funciona** con Spicetify. Si la tienes, desinstálala e instala la de spotify.com.

---

## 🚀 Instalación paso a paso

1. Ve a la sección **[Releases](../../releases)** de este repositorio y descarga **`Plugins.para.Spotify.exe`**.
2. Ábrelo.
   - Si Windows muestra el aviso azul *"Windows protegió su PC"*, pulsa **Más información → Ejecutar de todas formas**. (Es normal: el programa no está firmado con certificado de pago. Explicación en [Avisos importantes](#-avisos-importantes)).
3. Asegúrate de que **Spotify está instalado** (no hace falta tenerlo abierto).
4. En la lista **"Se instalará esto"**, **quita las casillas** de lo que no quieras. Por defecto viene todo marcado.
5. Pulsa **Instalar plugins**.
6. Espera un par de minutos **sin cerrar la ventana**. Verás cómo avanzan los tres pasos:
   - Preparando Spotify
   - Descargando e instalando Spicetify
   - Activando los plugins
7. Cuando termine, pulsa **Abrir Spotify**. En la barra lateral de Spotify tendrás el **Marketplace**. 🎉

---

## 🔌 Qué se instala

Todo aparece como una lista de casillas dentro del programa, **todas marcadas de serie**. Tú decides qué dejas.

### 🎨 Tema

| Tema | Descripción |
|---|---|
| [**DefaultDynamic**](https://github.com/JulienMaille/spicetify-dynamic-theme) | Versión retocada del tema por defecto, con modo claro/oscuro y **color de resalte que cambia según la portada** de la canción que suena. |

### 🧩 Plugins

| Plugin | Qué hace | Repositorio |
|---|---|---|
| **Adblockify** | Intenta bloquear anuncios y ventanas promocionales. *(Ver [avisos](#-avisos-importantes))* | [rxri/spicetify-extensions](https://github.com/rxri/spicetify-extensions) |
| **Playlist Icons** | Añade el icono de cada playlist en el menú contextual de *Añadir a playlist*. | [jeroentvb/spicetify-playlist-icons](https://github.com/jeroentvb/spicetify-playlist-icons) |
| **Playlist Labels** | Muestra **en qué playlists aparece cada canción**, directamente en la lista, con etiquetas para saltar a la playlist o quitar la canción. | [qixing-jk/spicetify-playlist-labels](https://github.com/qixing-jk/spicetify-playlist-labels) |
| **Upcoming Song** | Muestra la siguiente canción de la cola junto a la que está sonando. Se instalan también las demás extensiones de ese repositorio. | [fl3xm3ist3r/spicetifyExtensions](https://github.com/fl3xm3ist3r/spicetifyExtensions) |

> 💡 La lista puede variar si los autores de esos repositorios añaden o quitan algo. Si algún plugin no se descarga, el programa te lo dice al terminar y puedes reintentarlo volviendo a abrirlo.

---

## 🙋 Si ya tenías tus propios plugins o tema

El instalador **respeta lo que ya tengas**:

- **Plugins:** los nuevos se **añaden** a los que ya tenías. No se borra ni se cambia ninguno.
- **Tema:** solo se pone *DefaultDynamic* si **no tenías ya otro tema elegido**. Si usabas uno tuyo, se queda como estaba (el tema se descarga, pero no se activa).
- Si no quieres que se instale algo, **quita su casilla** antes de pulsar **Instalar plugins**.

---

## ➕ Añadir más plugins o temas

Tienes dos formas:

### 1. Pegar un enlace de GitHub en la propia aplicación

En la parte de abajo de la ventana está el cuadro **"¿Quieres otro plugin o tema? Pega su enlace de GitHub"**:

1. Copia la dirección de la página del plugin (empieza por `github.com`).
2. Pulsa **Pegar** (o pégala tú en el cuadro).
3. Pulsa **Instalar**. Se descarga y se activa solo.

Qué enlaces funcionan:
- El enlace a la **página del repositorio** de un plugin o tema.
- El enlace directo a un **archivo `.js`** del plugin.
- Plugins que publican su archivo `.js` en las **versiones (Releases)** del repositorio.

Qué enlaces no funcionan (el programa te lo explica):
- **Colecciones con muchos plugins:** pega el enlace directo al `.js` del que quieras.
- **Aplicaciones del Marketplace:** instálalas desde el propio Marketplace de Spotify.

> ⚠️ **Instala solo plugins de gente en la que confíes.** Un plugin es código que se ejecuta dentro de Spotify.

> ℹ️ Para usar esta opción primero tiene que estar instalado Spicetify, es decir, hay que haber pulsado **Instalar plugins** al menos una vez.

### 2. Desde el Marketplace de Spotify

1. Abre Spotify y busca **Marketplace** en la barra lateral.
2. Elige entre **Extensiones**, **Temas** o **Aplicaciones**, busca lo que quieras y pulsa **Instalar**.
3. Para **cambiar de tema**, instala el que prefieras desde la pestaña de temas.
4. Para **quitar un plugin**, ve a la pestaña **Instalados** y desactívalo o desinstálalo.

---

## 🔄 Si Spotify se actualiza y desaparece todo

Spotify se actualiza solo y, al hacerlo, **puede borrar los plugins**. Es una limitación de Spicetify, no un fallo del instalador.

**Comprobación automática:** al terminar la instalación, el programa crea una tarea de Windows llamada **"Plugins Spotify - Comprobacion"**. Cada vez que **inicias sesión**, espera unos 20 segundos y ejecuta `spicetify apply` en segundo plano, sin ventanas, para volver a aplicar tus plugins y tema.

**Limitaciones:**
- Si Spotify se actualiza mientras tienes el ordenador encendido, la reparación no se hace hasta el **siguiente inicio de sesión**.
- Si Spicetify todavía no es compatible con la nueva versión de Spotify, no habrá reparación posible hasta que Spicetify se actualice.
- Si ves que se han ido los plugins y la comprobación no los ha devuelto, **vuelve a abrir `Plugins.para.Spotify.exe` y pulsa Instalar plugins**. Se restaura todo en un par de minutos.

---

## 🛠️ Problemas frecuentes

**"No encuentro Spotify"**
Instala Spotify desde [spotify.com](https://www.spotify.com/download/) (no desde la Microsoft Store) y vuelve a abrir el programa.

**"No hay conexión a internet"**
Comprueba tu conexión y pulsa **Reintentar**. Si usas VPN o un antivirus muy estricto, prueba a desactivarlos un momento.

**"Está tardando demasiado"**
Normalmente es la conexión. Pulsa **Reintentar**.

**"No se han podido activar los plugins"**
Prueba esto, por orden:
1. Cierra Spotify del todo (también desde el icono junto al reloj).
2. Pulsa **Reintentar**.
3. Si sigue fallando: desinstala Spotify, instálalo de nuevo desde spotify.com y vuelve a probar.

**"¡Casi listo! Todo instalado salvo..."**
Algún plugin no se ha podido descargar (el programa dice cuál). Vuelve a abrir la aplicación y pulsa **Instalar plugins** para reintentarlo, o añádelo con su enlace de GitHub.

**Windows o el antivirus bloquea el programa**
El programa no está firmado digitalmente, así que Windows SmartScreen o algunos antivirus pueden avisar. Más abajo, en [Avisos importantes](#-avisos-importantes), se explica por qué. El código es público y puedes revisarlo o [crear el .exe tú mismo](#-crear-el-exe-tú-mismo).

Los detalles de lo ocurrido se guardan en `%TEMP%\sp_log.txt` (pega esa ruta en la barra del Explorador de archivos para abrirla).

---

## 🗑️ Desinstalar

Para quitar los plugins y el tema y dejar Spotify como estaba, haz esto **en este orden**:

1. Abre **PowerShell** y escribe:
   ```powershell
   & "$env:LOCALAPPDATA\spicetify\spicetify.exe" restore
   ```
2. Quita la comprobación automática, también en PowerShell:
   ```powershell
   schtasks /Delete /TN "Plugins Spotify - Comprobacion" /F
   ```
3. Borra estas carpetas:
   - `%LOCALAPPDATA%\PluginsSpotify`
   - `%LOCALAPPDATA%\spicetify`
   - `%APPDATA%\spicetify`
4. Borra `Plugins.para.Spotify.exe`.

Spotify seguirá funcionando con normalidad.

---

## ⚠️ Avisos importantes

- **No es un proyecto oficial.** No tiene relación con Spotify AB ni con el equipo de Spicetify. *Spotify* es una marca de sus propietarios.
- **Úsalo bajo tu responsabilidad.** Modificar el cliente de Spotify no está contemplado por Spotify y las actualizaciones pueden romper los plugins. Aunque Spicetify es muy usado, no hay garantías.
- **Sobre el bloqueo de anuncios:** el plugin *Adblockify* intenta eliminar anuncios, lo cual **va en contra de las condiciones de uso de Spotify**. Viene marcado de serie, pero puedes **quitar su casilla antes de instalar**, o desactivarlo después desde el Marketplace. Apoyar a los artistas con una cuenta Premium es siempre la mejor opción.
- **Plugins de terceros:** los plugins son código de otras personas que se ejecuta dentro de Spotify. Instala solo los de gente en la que confíes, sobre todo si los añades con un enlace.
- **Aviso de Windows SmartScreen:** al abrir el `.exe` descargado puede aparecer *"Windows protegió su PC"* con *editor desconocido*. Es porque el programa no está firmado con un certificado de firma de código (que es de pago). No significa que sea peligroso: puedes revisar todo el código en este repositorio.
- **Lo que descarga:** durante la instalación el programa baja archivos directamente de GitHub (Spicetify, su Marketplace y los repositorios de plugins listados arriba). Si alguno de esos proyectos cambia, el resultado también puede cambiar.
- **Tarea al iniciar sesión:** la comprobación automática se crea siempre al terminar la instalación. Cómo quitarla está explicado en [Desinstalar](#-desinstalar).
- **Solo Windows.** Las versiones de Mac y Linux no están soportadas.

---

## 🔨 Crear el .exe tú mismo

Si prefieres no fiarte del ejecutable, puedes generarlo desde el código.

**Necesitas:** Windows y [Python](https://www.python.org/downloads/) instalado.

1. Descarga o clona este repositorio.
2. Deja estos archivos juntos en una misma carpeta:
   - `Instalar-Spicetify.hta`
   - `launcher.py`
   - `icono.ico`
   - `crear_exe.bat`
3. Haz doble clic en **`crear_exe.bat`**.
4. El programa aparecerá en `dist\Plugins para Spotify.exe`.

---

## 🧠 Cómo funciona por dentro

Para quien tenga curiosidad:

| Archivo | Para qué sirve |
|---|---|
| `Instalar-Spicetify.hta` | La ventana del instalador (HTML + JavaScript) y los scripts que hacen el trabajo. |
| `launcher.py` | Pequeño lanzador: copia el `.hta` a una carpeta temporal y lo abre con `mshta.exe`. Así Windows no muestra el aviso de "editor desconocido" del `.hta`. |
| `crear_exe.bat` | Genera el `.exe` con PyInstaller, incluyendo el icono. |
| `icono.ico` | Icono de la aplicación. |

**Flujo de la instalación:**

1. La ventana (HTA) escribe en la carpeta temporal un script `.cmd` y otro de PowerShell (`sp_tools.ps1`) con tu selección, y los ejecuta en segundo plano.
2. El script comprueba la conexión, abre Spotify una vez si es la primera vez (para que cree sus archivos), lo cierra e instala Spicetify y el Marketplace con sus instaladores oficiales.
3. El script de PowerShell descarga cada plugin que has marcado en `%APPDATA%\spicetify\Extensions` y el tema en `%APPDATA%\spicetify\Themes\DefaultDynamic`, y los registra con `spicetify config`. El tema solo se activa si no tenías otro.
4. Se ejecuta `spicetify backup apply` (con alternativas si falla) y se comprueba que el Marketplace ha quedado instalado.
5. Se crea la tarea de inicio de sesión que vuelve a aplicar los cambios (`%LOCALAPPDATA%\PluginsSpotify`).

Al añadir un plugin con un enlace, el mismo script lee el `manifest.json` del repositorio (o el archivo `.js` directo, o la última versión publicada), lo descarga, lo registra y vuelve a aplicar los cambios.

La ventana va leyendo archivos de estado en `%TEMP%` para mostrar el progreso, y todo lo ocurrido se guarda en `%TEMP%\sp_log.txt`.

---

## 🙏 Créditos

Este proyecto no existiría sin el trabajo de otras personas:

- [**Spicetify**](https://github.com/spicetify/cli) y su [Marketplace](https://github.com/spicetify/marketplace)
- [**JulienMaille**](https://github.com/JulienMaille/spicetify-dynamic-theme) — tema DefaultDynamic
- [**rxri**](https://github.com/rxri/spicetify-extensions) — Adblockify
- [**jeroentvb**](https://github.com/jeroentvb/spicetify-playlist-icons) — Playlist Icons
- [**qixing-jk**](https://github.com/qixing-jk/spicetify-playlist-labels) — Playlist Labels
- [**fl3xm3ist3r**](https://github.com/fl3xm3ist3r/spicetifyExtensions) — Upcoming Song

Cada plugin y tema tiene su propia licencia, que puedes consultar en su repositorio.

---

## 📄 Licencia

Este proyecto se distribuye bajo la **[licencia MIT](LICENSE)**: puedes usarlo, copiarlo, modificarlo y compartirlo libremente, siempre que mantengas el aviso de copyright.

La licencia cubre **solo el código de este repositorio** (el instalador y el lanzador). Spicetify, los plugins y el tema que se descargan durante la instalación tienen **sus propias licencias**, que puedes consultar en cada uno de sus repositorios. El software se ofrece *tal cual*, sin ninguna garantía.

---

<p align="center">Hecho con ❤️ para tener Spotify a tu gusto.<br>Si te ha servido, ¡déjale una ⭐ al repositorio!</p>
