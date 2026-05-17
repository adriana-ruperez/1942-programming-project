# 1942 Retro Game

Juego arcade inspirado en *1942*, desarrollado en Python con [Pyxel](https://github.com/kitao/pyxel).

## Requisitos

- Python 3.10 o superior
- `pip`

## Clonar el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd 1942
```

Sustituye `<URL_DEL_REPOSITORIO>` por la URL real de tu repositorio en GitHub.

## Instalación

Se recomienda usar un entorno virtual limpio:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

En Windows:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecutar el juego

El juego debe ejecutarse desde la carpeta `scripts`, porque carga los recursos desde `../assets/App.pyxres`.

```bash
cd scripts
python app.py
```

Si estás usando el entorno virtual creado antes, también puedes ejecutar:

```bash
cd scripts
../venv/bin/python app.py
```

## Controles

- `Enter`: comenzar o reanudar la partida
- `Flechas`: mover el avión
- `Espacio`: disparar
- `Q`: salir del juego

## Estructura del proyecto

```text
1942/
├── assets/          # Recursos del juego (sprites, .pyxres)
├── scripts/         # Código fuente principal
├── requirements.txt # Dependencias de Python
└── README.md
```

## Notas

- No se recomienda subir la carpeta `venv/` al repositorio.
- Si el entorno virtual deja de funcionar en otra máquina, bórralo y créalo otra vez con los pasos de instalación.
