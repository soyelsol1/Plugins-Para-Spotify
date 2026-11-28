# 🎵 Plugins para Spotify

**Instalador de un solo clic para Windows que deja tu Spotify de escritorio con plugins y un tema ya instalados.**

Descargas el programa, **marcas los plugins que quieres** (todos, ninguno o solo algunos), le das a **Instalar plugins**, esperas un par de minutos y Spotify se abre solo con todo puesto. Sin comandos, sin PowerShell, sin copiar archivos a mano.

Por debajo usa [Spicetify](https://spicetify.app), la herramienta de código abierto para personalizar Spotify. Este proyecto solo automatiza todo el proceso.

> ⚠️ Proyecto de aficionado, **no afiliado a Spotify ni a Spicetify**. Léete la sección [Avisos importantes](#-avisos-importantes) antes de usarlo.

---

## 📋 Índice

- [¿Qué hace exactamente?](#-qué-hace-exactamente)
- [Requisitos](#-requisitos)
- [Instalación paso a paso](#-instalación-paso-a-paso)
- [Qué viene instalado de serie](#-qué-viene-instalado-de-serie)
- [Si ya tenías tus propios plugins o tema](#-si-ya-tenías-tus-propios-plugins-o-tema)
- [Añadir más plugins o cambiar el tema](#-añadir-más-plugins-o-cambiar-el-tema)
- [Si Spotify se actualiza y desaparece todo](#-si-spotify-se-actualiza-y-desaparece-todo)
- [Problemas frecuentes](#-problemas-frecuentes)
- [Desinstalar](#-desinstalar)
- [Avisos importantes](#-avisos-importantes)
- [Crear el .exe tú mismo](#-crear-el-exe-tú-mismo)
- [Cómo funciona por dentro](#-cómo-funciona-por-dentro)
- [Créditos](#-créditos)

---

## ✨ ¿Qué hace exactamente?

1. **Comprueba que tienes Spotify de escritorio** instalado.
2. **Descarga e instala Spicetify** y su **Marketplace** (una tienda dentro de Spotify para buscar más plugins y temas).
3. **Descarga e instala los plugins y el tema que hayas marcado** en la lista (puedes elegir todos, ninguno o los que quieras).
4. **Aplica los cambios** y **abre Spotify** ya personalizado.
5. Opcionalmente, **deja activada la reparación automática**: si Spotify se actualiza y pierde los plugins, se vuelven a poner solos (ver [más abajo](#-si-spotify-se-actualiza-y-desaparece-todo)).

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

1. Ve a la sección **[Releases](../../releases)** de este repositorio y descarga **`Plugins para Spotify.exe`**.
2. Abre el archivo.
   - Si Windows muestra el aviso azul *"Windows protegió su PC"*, pulsa **Más información → Ejecutar de todas formas**. (Es normal: el programa no está firmado con certificado de pago. Explicación en [Avisos importantes](#-avisos-importantes)).
3. Asegúrate de que **Spotify está instalado** (aunque no hace falta tenerlo abierto).
4. **Marca lo que quieres instalar.** Cada plugin tiene un interruptor (la bolita a la derecha = instalado, a la izquierda = no) con su descripción, y arriba a la derecha tienes los atajos **Todos** y **Ninguno**. Si no tocas nada, se instala lo que viene marcado de serie.
5. Pulsa **Instalar plugins**.
6. Espera un par de minutos **sin cerrar la ventana**. Verás cómo avanzan los tres pasos:
   - Preparando Spotify
   - Descargando e instalando Spicetify
   - Instalando plugins y tema
7. Cuando termine, **Spotify se abre solo** con los plugins y el tema ya puestos. 🎉

---

## 🔌 Qué puedes instalar

Todo aparece como una lista de interruptores dentro del programa. **Viene todo marcado de serie**, y tú decides qué dejas.

### 🎨 Tema

| Tema | Descripción |
|---|---|
| [**DefaultDynamic**](https://github.com/JulienMaille/spicetify-dynamic-theme) | Versión retocada del tema por defecto, con modo claro/oscuro automático, fondo con la carátula y **color de resalte que cambia según la portada** de la canción que suena. |

### 🧩 Plugins

Los plugins vienen de estos repositorios (la lista puede variar si sus autores cambian algo):

#### [rxri/spicetify-extensions](https://github.com/rxri/spicetify-extensions)
| Plugin | Qué hace | Marcado de serie |
|---|---|---|
| **Adblockify** | Intenta bloquear anuncios y ventanas promocionales. *(Ver [avisos](#-avisos-importantes))* | ✅ |
| **Writeify** | Permite tomar notas sobre canciones, álbumes y artistas (añade un botón arriba a la izquierda). | ✅ |
| **Phrase to Playlist** | Convierte una frase en una playlist con canciones cuyos títulos forman esa frase. | ✅ |
| **Wikify** | Muestra la página de Wikipedia de un artista. | ✅ |

#### [daksh2k/Spicetify-stuff](https://github.com/daksh2k/Spicetify-stuff)
| Plugin | Qué hace |
|---|---|
| **Save Playlists** | Guarda una copia de cualquier playlist. |
| **Play Next** | Añade canciones, álbumes o playlists al principio de la cola. |
| **Volume Percentage** | Muestra el porcentaje de volumen. |
| **Atajos de teclado extra** | Más atajos de teclado para controlar Spotify. |
| **Modo pantalla completa** | Pantalla completa con la carátula y los controles. |
| **Auto Skip** | Salta automáticamente remixes, versiones acústicas, en directo, etc. |

Todos marcados de serie. Consulta su [lista completa](https://github.com/daksh2k/Spicetify-stuff/blob/master/EXTENSIONS.md).

#### [qixing-jk/spicetify-playlist-labels](https://github.com/qixing-jk/spicetify-playlist-labels) ✅
Muestra **en qué playlists aparece cada canción**, directamente en la lista de canciones, con etiquetas para saltar a la playlist o quitar la canción.

#### [jeroentvb/spicetify-playlist-icons](https://github.com/jeroentvb/spicetify-playlist-icons) ✅
Añade el **icono de cada playlist** en el menú contextual de *Añadir a playlist*.

#### [fl3xm3ist3r/spicetifyExtensions](https://github.com/fl3xm3ist3r/spicetifyExtensions) ✅
**Upcoming Song**: muestra la siguiente canción de la cola junto a la que está sonando.

> 💡 Se han dejado fuera a propósito *Song Stats*, *Feature Shuffle* (dependen de funciones de Spotify que ya no funcionan bien) y *Format Colors* (solo sirve para crear temas). Si los quieres, instálalos a mano desde el Marketplace.

---

## 🙋 Si ya tenías tus propios plugins o tema

El instalador **respeta lo que ya tengas**:

- Si **ya tenías plugins** configurados en Spicetify → **no se toca ninguno** y no se añade ninguno de la lista, aunque los marques.
- Si **ya tenías un tema** puesto → **no se cambia**.
- Si solo tenías el tema por defecto o ninguno → se instala *DefaultDynamic*.
- Si usas el instalador sobre una instalación anterior de este mismo programa, **tus cambios se mantienen**: no te vuelve a poner lo que hayas quitado.

---

## ➕ Añadir más plugins o cambiar el tema

Todo se hace desde dentro de Spotify con el **Marketplace**:

1. Abre Spotify.
2. En la barra lateral, busca **Marketplace**.
3. Elige entre **Extensiones**, **Temas** o **Aplicaciones**, busca lo que quieras y pulsa **Instalar**.
4. Para **cambiar de tema**: entra en la pestaña de temas, instala el que prefieras y se aplicará en lugar de DefaultDynamic.
5. Para **quitar un plugin**: pestaña **Instalados** → desactívalo o desinstálalo.

---

## 🔄 Si Spotify se actualiza y desaparece todo

Spotify se actualiza solo y, al hacerlo, **puede borrar los plugins**. Es una limitación de Spicetify, no un fallo del instalador.

### Reparación automática (recomendada)

En la lista del instalador hay una casilla, **"Reparar solo tras actualizaciones de Spotify"**, marcada de serie. Si la dejas marcada:

1. Se crea una pequeña tarea **oculta** que arranca con Windows (una entrada en `HKCU\...\Run`, sin permisos de administrador).
2. Cada minuto comprueba si Spotify ha cambiado de versión.
3. Si ha cambiado y **Spotify está cerrado**, vuelve a aplicar tus plugins y tema en segundo plano, sin ventanas.
4. Si Spotify está **abierto** en ese momento, espera a que lo cierres para no cortarte la música. La próxima vez que lo abras, los plugins ya estarán.

**Limitaciones:**
- Si Spotify se actualiza mientras lo usas, los plugins no vuelven hasta que lo cierras.
- Gasta muy poco, pero es un proceso de PowerShell que está siempre en segundo plano.
- Algunos antivirus pueden fijarse en un programa que se ejecuta al iniciar Windows. El código es público y puedes desactivarlo cuando quieras (abajo).
- Si Spicetify no es compatible todavía con la nueva versión de Spotify, no habrá reparación que valga hasta que se actualice Spicetify. Tras tres intentos fallidos, deja de insistir con esa versión. El detalle queda en `%APPDATA%\PluginsParaSpotify\repair.log`.

**Para desactivarla:** vuelve a abrir el programa, desmarca la casilla y pulsa **Instalar plugins** de nuevo, o usa **Quitar plugins y restaurar Spotify**, que también la elimina.

### A mano

Si prefieres no usar la reparación automática: vuelve a abrir `Plugins para Spotify.exe` y pulsa **Instalar plugins**. Se restaura todo en un par de minutos y se mantienen tus plugins y tema.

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

**Windows o el antivirus bloquea el programa**
El programa no está firmado digitalmente, así que Windows SmartScreen o algunos antivirus pueden avisar. Más abajo, en [Avisos importantes](#-avisos-importantes), se explica por qué. El código es público y puedes revisarlo o [crear el .exe tú mismo](#-crear-el-exe-tú-mismo).

**Falta algún plugin**
Si una descarga falla, el instalador sigue con el resto. Puedes añadir el que falte desde el Marketplace. El detalle de lo ocurrido queda en el archivo `%TEMP%\sp_log.txt` (pégalo en la carpeta de Windows para abrirlo).

---

## 🗑️ Desinstalar

**Forma fácil:** abre `Plugins para Spotify.exe` y pulsa **Quitar plugins y restaurar Spotify** (abajo del todo). Te pide confirmación, deja Spotify como estaba, quita la reparación automática y borra Spicetify del ordenador.

**A mano**, si lo prefieres:

1. Abre **PowerShell** y escribe:
   ```powershell
   & "$env:LOCALAPPDATA\spicetify\spicetify.exe" restore
   ```
2. Si además quieres borrar Spicetify del todo, elimina estas carpetas:
   - `%LOCALAPPDATA%\spicetify`
   - `%APPDATA%\spicetify`
   - `%APPDATA%\PluginsParaSpotify` (la reparación automática)
3. Quita la entrada `PluginsParaSpotifyRepair` de `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` (por ejemplo con `Administrador de tareas → Inicio`).
4. Borra `Plugins para Spotify.exe`.

Spotify seguirá funcionando con normalidad.

---

## ⚠️ Avisos importantes

- **No es un proyecto oficial.** No tiene relación con Spotify AB ni con el equipo de Spicetify. *Spotify* es una marca de sus propietarios.
- **Úsalo bajo tu responsabilidad.** Modificar el cliente de Spotify no está contemplado por Spotify y las actualizaciones pueden romper los plugins. Aunque Spicetify es muy usado, no hay garantías.
- **Sobre el bloqueo de anuncios:** el plugin *Adblockify* intenta eliminar anuncios, lo cual **va en contra de las condiciones de uso de Spotify**. Viene marcado de serie, pero puedes **desmarcarlo en la lista antes de instalar**, o desactivarlo después desde el Marketplace. Apoyar a los artistas con una cuenta Premium es siempre la mejor opción.
- **Aviso de Windows SmartScreen:** al abrir el `.exe` descargado puede aparecer *"Windows protegió su PC"* con *editor desconocido*. Es porque el programa no está firmado con un certificado de firma de código (que es de pago). No significa que sea peligroso: puedes revisar todo el código en este repositorio.
- **Lo que descarga:** durante la instalación el programa baja archivos directamente de GitHub (Spicetify, su Marketplace y los repositorios de plugins listados arriba). Si alguno de esos proyectos cambia, el resultado también puede cambiar.
- **Tarea en segundo plano:** la reparación automática es opcional y se puede quitar en cualquier momento. Si no la quieres, desmarca la casilla.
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

1. La ventana (HTA) guarda en la carpeta temporal tu selección (`sp_sel.txt`), un script `.cmd` y otro de PowerShell, y los ejecuta en segundo plano.
2. El script comprueba la conexión, cierra Spotify si estaba abierto e instala Spicetify y el Marketplace con sus instaladores oficiales.
3. El script de PowerShell lee la configuración de Spicetify (`config-xpui.ini`) para saber si ya tienes plugins o tema propios.
4. Si no los tienes, descarga solo los plugins que has marcado en `%APPDATA%\spicetify\Extensions` y el tema en `%APPDATA%\spicetify\Themes\DefaultDynamic`, y los registra con `spicetify config`.
5. Se ejecuta `spicetify backup apply` y se abre Spotify.

6. Si has dejado marcada la reparación automática, se copia `repair.ps1` a `%APPDATA%\PluginsParaSpotify`, se registra en el inicio de Windows y se guarda una "huella" de Spotify (versión y tamaño/fecha de `xpui.spa`). Cuando esa huella cambia, ejecuta `spicetify backup apply`.

La ventana va leyendo archivos de estado en `%TEMP%` para mostrar el progreso, y todo lo ocurrido se guarda en `%TEMP%\sp_log.txt`. El botón de restaurar ejecuta `spicetify restore` y, si sale bien, borra las carpetas de Spicetify.

---

## 🙏 Créditos

Este proyecto no existiría sin el trabajo de otras personas:

- [**Spicetify**](https://github.com/spicetify/cli) y su [Marketplace](https://github.com/spicetify/marketplace)
- [**JulienMaille**](https://github.com/JulienMaille/spicetify-dynamic-theme) — tema DefaultDynamic
- [**rxri**](https://github.com/rxri/spicetify-extensions) y [**CharlieS1103**](https://github.com/CharlieS1103) — colección de extensiones
- [**daksh2k**](https://github.com/daksh2k/Spicetify-stuff) — extensiones de utilidad
- [**qixing-jk**](https://github.com/qixing-jk/spicetify-playlist-labels) y [Scott Duffey](https://github.com/duffey) — Playlist Labels
- [**jeroentvb**](https://github.com/jeroentvb/spicetify-playlist-icons) — Playlist Icons
- [**fl3xm3ist3r**](https://github.com/fl3xm3ist3r/spicetifyExtensions) — Upcoming Song

Cada plugin y tema tiene su propia licencia, que puedes consultar en su repositorio.

---

## 📄 Licencia

Este proyecto se distribuye bajo la **[licencia MIT](LICENSE)**: puedes usarlo, copiarlo, modificarlo y compartirlo libremente, siempre que mantengas el aviso de copyright.

La licencia cubre **solo el código de este repositorio** (el instalador y el lanzador). Spicetify, los plugins y el tema que se descargan durante la instalación tienen **sus propias licencias**, que puedes consultar en cada uno de sus repositorios. El software se ofrece *tal cual*, sin ninguna garantía.

---

<p align="center">Hecho con ❤️ para tener Spotify a tu gusto.<br>Si te ha servido, ¡déjale una ⭐ al repositorio!</p>
