# Api Gatewai

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/raulodev/api-gatewai)

API Gateway construida con **FastAPI** para centralizar el acceso a servicios de IA.
Actualmente incluye integración con **Google Gemini** y protección por **API Key** para todos los endpoints de la versión `v1`.

## Características

- FastAPI + documentación automática con Swagger (`/docs`)
- Endpoint para generar respuestas con Google Gemini
- Middleware de autenticación por cabecera `GATEWAY_API_KEY`
- Página de inicio simple en `/` usando Jinja2

## Estructura del proyecto

```text
app/
├── api/
│   ├── deps.py                # Validación de API Key
│   ├── main.py                # Router principal v1
│   └── routes/
│       ├── common.py          # Esquemas de respuesta compartidos
│       └── google.py          # Endpoints de Google Gemini
├── core/
│   └── config.py              # Configuración y variables de entorno
├── templates/
│   └── index.html             # Home del proyecto
└── main.py                    # App FastAPI y arranque local
```

## Requisitos

- Python `3.12.x`
- Dependencias del archivo `requirements.txt` o `pyproject.toml`

## Variables de entorno

Define estas variables antes de iniciar la API:

```bash
export GEMINI_API_KEY="tu_api_key_de_gemini"
export GATEWAY_API_KEY="tu_api_key_privada_del_gateway"
```

### Variables usadas

- `GEMINI_API_KEY`: clave para consumir Google Gemini
- `GATEWAY_API_KEY`: clave que el cliente debe enviar en cada petición al gateway

## Instalación

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecución local

```bash
python -m app.main
```

La API se levanta por defecto en:

- `http://localhost:5001`
- Swagger UI: `http://localhost:5001/docs`

## Autenticación

Todos los endpoints bajo `/api/v1` requieren cabecera:

```http
GATEWAY_API_KEY: <tu_gateway_api_key>
```

Si la clave no coincide, responde `401 Invalid API Key`.

## Endpoints

### `POST /api/v1/google/response`

Genera una respuesta con el modelo de Gemini indicado.

#### Body

```json
{
  "model": "gemini-2.0-flash",
  "prompt": "Explica qué es un API Gateway en una frase"
}
```

#### Respuesta exitosa

```json
{
  "text": "...respuesta generada..."
}
```

#### Ejemplo con `curl`

```bash
curl -X POST "http://localhost:5001/api/v1/google/response" \
  -H "Content-Type: application/json" \
  -H "GATEWAY_API_KEY: tu_api_key_privada_del_gateway" \
  -d '{
    "model": "gemini-2.0-flash",
    "prompt": "Dame 3 ideas de nombres para una startup de ciberseguridad"
  }'
```
