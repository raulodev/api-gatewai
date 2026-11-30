# Api Gatewai

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/raulodev/api-gatewai)

API gateway construida con **FastAPI** para centralizar el acceso a proveedores de IA.
Incluye integración con **Google Gemini** y **OpenRouter**, una interfaz común para las peticiones y protección mediante API Key para todos los endpoints de la versión `v1`.

## Características

- API REST construida con FastAPI y documentación automática en Swagger (`/docs`).
- Integración con Google Gemini.
- Integración con OpenRouter mediante el SDK de OpenAI.
- Respuestas de texto o JSON estructurado mediante un esquema Pydantic compatible.
- Autenticación de todos los endpoints `/api/v1` mediante `GATEWAY_API_KEY`.
- Página de inicio HTML en `/`, renderizada con Jinja2.

## Estructura del proyecto

```text
app/
├── api/
│   ├── deps.py                # Validación de API Key
│   ├── main.py                # Router principal v1
│   └── routes/
│       ├── common.py          # Esquemas de respuesta compartidos
│       ├── google.py          # Endpoints de Google Gemini
│       └── openrouter.py      # Endpoints de OpenRouter
├── core/
│   └── config.py              # Configuración y variables de entorno
├── templates/
│   └── index.html             # Home del proyecto
└── main.py                    # App FastAPI y arranque local
```

## Requisitos

- Python `3.12.x`.
- Una API Key de Google Gemini y/o OpenRouter.
- Las dependencias de `requirements.txt`.

## Variables de entorno

Copia el archivo de ejemplo y configura las claves necesarias:

```bash
cp .env.example .env
```

Las variables disponibles son:

- `GATEWAY_API_KEY`: clave privada que el cliente debe enviar en cada petición.
- `GEMINI_API_KEY`: clave para consumir Google Gemini.
- `OPENROUTER_API_KEY`: clave para consumir OpenRouter.

También puedes exportarlas directamente en la terminal:

```bash
export GATEWAY_API_KEY="tu_api_key_privada"
export GEMINI_API_KEY="tu_api_key_de_gemini"
export OPENROUTER_API_KEY="tu_api_key_de_openrouter"
```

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

El servidor se inicia por defecto en:

- `http://localhost:5001`
- Documentación Swagger: `http://localhost:5001/docs`
- Documentación ReDoc: `http://localhost:5001/redoc`
- Inicio: `http://localhost:5001/`

También puede iniciarse directamente con Uvicorn:

```bash
uvicorn app.main:app --host 127.0.0.1 --port 5001 --reload
```

## Autenticación

Todos los endpoints bajo `/api/v1` requieren la cabecera:

```http
GATEWAY_API_KEY: <tu_gateway_api_key>
```

Una clave ausente o incorrecta devuelve `401` con el mensaje `Invalid API Key`.

## Endpoints

### `POST /api/v1/google/response`

Genera una respuesta con Google Gemini.

### `POST /api/v1/openrouter/response`

Genera una respuesta con OpenRouter.

Ambos endpoints aceptan el mismo cuerpo de petición.

#### Cuerpo

```json
{
  "model": "gemini-2.0-flash",
  "prompt": "Explica qué es un API Gateway en una frase",
  "system_instructions": "Responde de forma breve",
  "structured_output": null
}
```

- `model` (obligatorio): identificador del modelo.
- `prompt` (obligatorio): contenido enviado al proveedor.
- `system_instructions` (opcional): instrucciones de sistema.
- `structured_output` (opcional): esquema JSON utilizado para solicitar una respuesta estructurada.

Ejemplo de esquema JSON:

```json
{
  "model": "google/gemini-2.5-flash",
  "prompt": "Devuelve tres nombres para una startup",
  "system_instructions": "Devuelve únicamente datos JSON",
  "structured_output": {
    "type": "object",
    "properties": {
      "names": {
        "type": "array",
        "items": {
          "type": "string"
        }
      }
    },
    "required": ["names"]
  }
}
```

#### Respuesta con texto

```json
{
  "text": "...respuesta generada...",
  "json_data": null
}
```

#### Respuesta estructurada

```json
{
  "text": null,
  "json_data": {
    "names": ["Ejemplo Uno", "Ejemplo Dos", "Ejemplo Tres"]
  }
}
```

#### Ejemplo con Google Gemini

```bash
curl -X POST "http://localhost:5001/api/v1/google/response" \
  -H "Content-Type: application/json" \
  -H "GATEWAY_API_KEY: tu_api_key_privada_del_gateway" \
  -d '{
    "model": "gemini-2.0-flash",
    "prompt": "Dame 3 ideas de nombres para una startup de ciberseguridad"
  }'
```

#### Ejemplo con OpenRouter

```bash
curl -X POST "http://localhost:5001/api/v1/openrouter/response" \
  -H "Content-Type: application/json" \
  -H "GATEWAY_API_KEY: tu_api_key_privada_del_gateway" \
  -d '{
    "model": "google/gemini-2.5-flash",
    "prompt": "Explica qué es un API Gateway en una frase"
  }'
```
