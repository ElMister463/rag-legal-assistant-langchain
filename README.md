# ⚖️ Legal RAG Assistant

Aplicación desarrollada con **LangChain, OpenAI, ChromaDB y Streamlit** que permite hacer consultas sobre contratos legales utilizando un sistema **RAG (Retrieval Augmented Generation)**.

El sistema procesa documentos PDF, genera embeddings y permite hacer preguntas sobre el contenido de los contratos mediante un modelo de lenguaje.

---

# 🚀 Características

* Carga y procesamiento de documentos PDF
* Generación de embeddings
* Almacenamiento en base vectorial **ChromaDB**
* Recuperación semántica de información
* Generación de respuestas con **LLM**
* Interfaz interactiva con **Streamlit**

---

# 🛠 Tecnologías utilizadas

* Python
* LangChain
* OpenAI API
* ChromaDB
* Streamlit

-

# ⚙️ Instalación

## 1️⃣ Clonar el repositorio

```
git clone https://github.com/TU_USUARIO/legal-rag-assistant.git
cd legal-rag-assistant
```

---

## 2️⃣ Crear entorno virtual

```
python -m venv venv
```

Activar entorno:

Windows

```
venv\Scripts\activate
```

Linux / Mac

```
source venv/bin/activate
```

---

## 3️⃣ Instalar dependencias

```
pip install -r requirements.txt
```

---

## 4️⃣ Configurar variables de entorno

Crear un archivo `.env` basado en `.env.example`.

Ejemplo:

```
OPENAI_API_KEY=tu_api_key_aqui
```

---

# 🧠 Preparar la base vectorial (Indexación)

Antes de usar la aplicación es necesario **procesar los documentos y generar los embeddings**.

Coloca los documentos PDF dentro de la carpeta:

```
contratos/
```

Luego ejecuta:

```
python vector_stores.py
```

Este proceso:

1. Carga los documentos PDF
2. Divide el texto en chunks
3. Genera embeddings con OpenAI
4. Guarda la base vectorial en **ChromaDB**

---

# ▶️ Ejecutar la aplicación

Una vez creada la base vectorial, ejecuta:

```
streamlit run app.py
```

Esto abrirá la interfaz web donde podrás hacer preguntas sobre los documentos legales.

---

