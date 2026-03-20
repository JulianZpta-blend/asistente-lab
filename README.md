# AWS Certification Assistant

Asistente conversacional especializado en certificaciones AWS, construido con **Streamlit** y **Amazon Bedrock**.

**Temas cubiertos:**
- AWS Certified AI Practitioner (AIF-C01)
- AWS Certified Cloud Practitioner (CLF-C02)
- Generative AI en AWS (Bedrock, SageMaker, RAG, etc.)

---

## Requisitos previos

- Docker y Docker Compose instalados
- Cuenta AWS con acceso a Amazon Bedrock habilitado
- Modelo habilitado en la consola de Bedrock (Model Access)

### Habilitar acceso al modelo en AWS

1. Ir a **Amazon Bedrock** → **Model access** en la consola AWS
2. Solicitar acceso al modelo `anthropic.claude-3-5-sonnet-20241022-v2:0` (u otro)
3. Esperar aprobación (generalmente inmediata para Claude)

### Permisos IAM necesarios

El usuario o rol AWS debe tener la siguiente política:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel",
        "bedrock:Converse"
      ],
      "Resource": "*"
    }
  ]
}
```

---

## Configuración

1. Clonar el repositorio:
   ```bash
   git clone <url-del-repositorio>
   cd asistente-lab
   ```

2. Crear el archivo de variables de entorno:
   ```bash
   cp .env.example .env
   ```

3. Editar `.env` con tus credenciales reales:
   ```
   AWS_ACCESS_KEY_ID=AKIA...
   AWS_SECRET_ACCESS_KEY=...
   AWS_REGION=us-east-1
   MODEL_ID=anthropic.claude-3-5-sonnet-20241022-v2:0
   ```

> **Importante:** El archivo `.env` está en `.gitignore` y **nunca debe subirse al repositorio**.

---

## Ejecución con Docker

```bash
# Construir y levantar el contenedor
docker-compose up --build

# En segundo plano
docker-compose up --build -d

# Ver logs
docker-compose logs -f

# Detener
docker-compose down
```

Abrir en el navegador: **http://localhost:8501**

---

## Ejecución local (sin Docker)

```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# Instalar dependencias
pip install -r requirements.txt

# Cargar variables de entorno
export $(cat .env | xargs)

# Ejecutar
streamlit run app.py
```

---

## Estructura del proyecto

```
asistente-lab/
├── app.py              # Interfaz Streamlit y manejo de sesión
├── bedrock_client.py   # Integración con Amazon Bedrock (boto3)
├── prompts.py          # Prompt del sistema (personalidad del asistente)
├── requirements.txt    # Dependencias Python
├── Dockerfile          # Imagen del contenedor
├── docker-compose.yml  # Orquestación local
├── .env.example        # Plantilla de variables de entorno
├── .gitignore          # Excluye .env y credenciales
└── README.md           # Este archivo
```

---

## Seguridad

- Las credenciales se pasan exclusivamente por variables de entorno
- `.env` está en `.gitignore` — nunca se sube al repositorio
- El `Dockerfile` no copia `.env` ni credenciales a la imagen
- `docker-compose.yml` usa `env_file` para inyectar variables en tiempo de ejecución
