# VIERNES — Asistente personal

VIERNES es un asistente personal modular. El objetivo inicial es construir una API segura y extensible para integrar correo electrónico, calendario, memoria y notificaciones inteligentes.

## Estado actual

**Versión:** 0.1.0 — Fundación del proyecto

Incluye:
- API con FastAPI.
- Configuración centralizada mediante variables de entorno.
- Endpoint raíz y comprobación de salud.
- Pruebas automatizadas iniciales.
- Plantilla de entorno y exclusión de secretos en Git.

## Requisitos

- Python 3.11 o superior.
- Git.
- Windows PowerShell, Terminal o una consola compatible.

## Instalación en Windows (PowerShell)

Clona el repositorio y entra en la carpeta:

```powershell
git clone https://github.com/joselopez17-dev/viernes.git
cd viernes
git switch develop
```

Crea y activa el entorno virtual:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instala las dependencias:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Crea tu archivo local de variables de entorno:

```powershell
Copy-Item .env.example .env
```

## Ejecutar VIERNES

```powershell
uvicorn app.main:app --reload
```

Abre la documentación interactiva en http://127.0.0.1:8000/docs.

Comprobación de salud: http://127.0.0.1:8000/api/v1/health.

## Ejecutar pruebas

```powershell
python -m pytest
```

## Estructura

```text
viernes/
├── app/
│   ├── api/
│   │   └── routes.py
│   ├── core/
│   │   └── config.py
│   └── main.py
├── tests/
│   └── test_health.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Seguridad

- No subas el archivo `.env` a GitHub.
- No escribas claves API, contraseñas ni tokens en el código.
- Usa `.env.example` únicamente para documentar nombres de variables, nunca valores secretos.
- Las integraciones externas se añadirán por módulos y con permisos mínimos.

## Próximos pasos

1. Verificar la instalación y las pruebas en el equipo local.
2. Incorporar conexión segura a MongoDB.
3. Diseñar el módulo de correo electrónico.
4. Integrar calendario y notificaciones.
5. Añadir memoria y capacidades de IA.
