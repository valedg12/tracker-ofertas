#  Tracker de Ofertas de Videojuegos

Una API RESTful ligera construida en Python para rastrear, consultar y almacenar el historial de precios de videojuegos. Se integra con la API pública de CheapShark para obtener datos en tiempo real y utiliza SQLite para persistir el historial de ofertas.

## 🚀 Tecnologías Utilizadas

* **Lenguaje:** Python 3
* **Framework:** FastAPI
* **Base de Datos:** SQLite
* **Librerías:** `requests` (consumo de APIs externas), `uvicorn` (servidor ASGI).

---

## 🛠️ Instalación y Configuración Local

Para correr este proyecto en tu propia máquina, seguí estos pasos:

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/TU_USUARIO/tracker-ofertas.git](https://github.com/TU_USUARIO/tracker-ofertas.git)
   cd tracker-ofertas
   ```

2. **Crear y activar el entorno virtual:**
   ```bash
   python -m venv env
   # En Windows:
   .\env\Scripts\activate
   # En Mac/Linux:
   source env/bin/activate
   ```

3. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Iniciar el servidor:**
   ```bash
   npm run dev
   # O directamente con uvicorn:
   uvicorn main:app --reload
   ```
   *El servidor se iniciará en `http://127.0.0.1:8000` y creará automáticamente la base de datos `ofertas.db` en el primer arranque.*

---

## 📌 Documentación de la API (Endpoints)

Gracias a FastAPI, la documentación interactiva (Swagger UI) se genera automáticamente. Una vez iniciado el servidor, podés acceder a ella y probar las rutas desde: **`http://127.0.0.1:8000/docs`**

| Método | Ruta | Descripción |
| :--- | :--- | :--- |
| **GET** | `/` | Endpoint de prueba para verificar el estado del servidor. |
| **GET** | `/api/ofertas/{juego}` | Consulta la API de CheapShark y devuelve las 5 mejores ofertas actuales para el juego indicado. |
| **POST** | `/api/guardar` | Guarda una oferta específica en la base de datos local SQLite. |
| **GET** | `/api/historial` | Devuelve el registro histórico completo de todas las ofertas guardadas. |

---

## 💡 Estructura de Datos (JSON)

Para guardar una oferta mediante el método `POST` en `/api/guardar`, se debe enviar el siguiente formato:

```json
{
  "juego": "Resident Evil 4",
  "precio": "$19.99",
  "descuento": "50%"
}
```
