# VIERNES — Asistente personal

VIERNES es un asistente personal modular. El objetivo inicial es construir una API segura y extensible para integrar correo electrónico, calendario, memoria y notificaciones inteligentes.

## Estado actual

**Versión:** 0.2.0 — Primera integración con MongoDB

Incluye:
- API con FastAPI y ciclo de vida gestionado con `lifespan`.
- Configuración centralizada mediante variables de entorno.
- Cliente asíncrono oficial de PyMongo.
- Endpoint de comprobación de salud de la API.
- Endpoint `GET /api/v1/database/ping` para verificar MongoDB Atlas.
- Script local que prueba ping, escritura, lectura y limpieza de un documento temporal.
- Pruebas automatizadas sin requerir una conexión real a Atlas.
- Plantilla de entorno y exclusión de secretos en Git.

## Requisitos

- Python 3.14 recomendado para el entorno actual del proyecto (Python 3.11+ también es válido).
- Git.
- Windows PowerShell, Terminal o una consola compatible.
- Una instancia MongoDB Atlas y sus credenciales de base de datos.

## Instalación en Windows (PowerShell)

Clona el repositorio y entra en la carpeta:

```powershell
git clone https://github.com/joselopez17-dev/viernes.git
cd viernes
git switch develop
```

Crea y activa el entorno virtual:

```powershell
py -m venv .venv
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
notepad .env
```

Completa `MONGODB_URI` con la cadena de conexión de Atlas y conserva `MONGODB_DATABASE=viernes`.

**No compartas ni subas el archivo `.env`.** Está excluido de Git.

## Ejecutar VIERNES

```powershell
python -m uvicorn app.main:app --reload
```

Abre la documentación interactiva en http://127.0.0.1:8000/docs.

Comprobación de salud de la API: http://127.0.0.1:8000/api/v1/health.

Comprobación de MongoDB: http://127.0.0.1:8000/api/v1/database/ping.

## Probar conexión, escritura y lectura de MongoDB

Desde una segunda terminal, con el entorno virtual activado y ubicado en la raíz del proyecto:

```powershell
python -m scripts.test_database
```

El script inserta un documento temporal, lo recupera y lo elimina. No guarda datos permanentes.

## Ejecutar pruebas automatizadas

```powershell
python -m pytest
```

Las pruebas de API usan un cliente simulado para no depender de una conexión real a MongoDB Atlas.

## Estructura

```text
viernes/
├── app/
│   ├── api/
│   │   └── routes.py
│   ├── core/
│   │   ├── config.py
│   │   └── database.py
│   └── main.py
├── scripts/
│   ├── __init__.py
│   └── test_database.py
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
- Mantén la lista de IP de Atlas restringida a las direcciones necesarias.
- Utiliza un usuario de base de datos con permisos mínimos sobre la base de datos `viernes`.
- Los endpoints de diagnóstico no devuelven la cadena de conexión ni las credenciales.

## Próximos pasos

1. Verificar la instalación y las pruebas en el equipo local.
2. Probar conexión real con MongoDB Atlas.
3. Diseñar el módulo de memoria.
4. Integrar correo y calendario.
5. Añadir notificaciones y capacidades de IA.
