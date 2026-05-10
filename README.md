# 🛒 ShopVerse API

API REST desarrollada con Django Rest Framework para la gestión de productos y proveedores de una tienda online.

---

# 📌 Descripción del Proyecto

ShopVerse API es una aplicación backend desarrollada utilizando Django y Django Rest Framework que permite administrar productos y proveedores mediante operaciones CRUD RESTful.

El sistema fue diseñado siguiendo buenas prácticas de desarrollo backend, arquitectura modular y control de versiones con Git y GitHub.

La API permite:

✅ Registrar proveedores  
✅ Registrar productos  
✅ Relacionar productos con proveedores  
✅ Buscar productos por nombre  
✅ Realizar operaciones CRUD completas  
✅ Consumir endpoints mediante Postman  

---

# 🚀 Tecnologías Utilizadas

- Python 3
- Django
- Django Rest Framework
- SQLite3
- Git
- GitHub
- Postman
- Visual Studio Code

---

# 📂 Estructura del Proyecto

```bash
shopverse_api/
│
├── productos/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── proveedores/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── docs/
│   ├── 01-get-proveedores.png
│   ├── 02-post-proveedor.png
│   ├── 03-put-proveedor.png
│   ├── 04-delete-proveedor.png
│   ├── 05-get-productos.png
│   ├── 06-post-producto.png
│   ├── 07-put-producto.png
│   ├── 08-delete-producto.png
│   ├── 09-search-producto.png
│   └── 10-relacion-producto-proveedor.png
│
├── config/
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Instalación y Configuración

# 1️⃣ Clonar repositorio

```bash
git clone https://github.com/SheylaChuco/shopverse_api.git
```

---

# 2️⃣ Ingresar al proyecto

```bash
cd shopverse_api
```

---

# 3️⃣ Crear entorno virtual

```bash
python -m venv venv
```

---

# 4️⃣ Activar entorno virtual

## Windows

```bash
venv\Scripts\activate
```

---

# 5️⃣ Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# 6️⃣ Ejecutar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

---

# 7️⃣ Ejecutar servidor

```bash
python manage.py runserver
```

---

# 🌐 URL Base de la API

```bash
http://127.0.0.1:8000/
```

---

# 📌 Funcionalidades Implementadas

✅ CRUD completo de proveedores  
✅ CRUD completo de productos  
✅ Relación entre productos y proveedores  
✅ Filtro de búsqueda por nombre del producto  
✅ Respuestas JSON personalizadas  
✅ API RESTful con Django Rest Framework  
✅ Serializers y Generic Views  
✅ URLs organizadas por aplicación  

---

# 🗄️ Modelos del Sistema

# 🏢 Modelo Proveedor

| Campo | Tipo |
|---|---|
| nombre | CharField |
| correo_contacto | EmailField |

---

# 🛒 Modelo Producto

| Campo | Tipo |
|---|---|
| nombre | CharField |
| precio | DecimalField |
| stock | IntegerField |
| proveedor | ForeignKey |

---

# 🔗 Relación entre Entidades

Cada producto está asociado a un proveedor mediante una relación `ForeignKey`.

Esto permite:

- Un proveedor puede tener múltiples productos.
- Un producto pertenece a un único proveedor.

---

# 📌 Endpoints de la API

# 🏢 Proveedores

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api/proveedores/` | Listar proveedores |
| POST | `/api/proveedores/` | Crear proveedor |
| PUT | `/api/proveedores/{id}/` | Actualizar proveedor |
| DELETE | `/api/proveedores/{id}/` | Eliminar proveedor |

---

# 🛒 Productos

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api/productos/` | Listar productos |
| POST | `/api/productos/` | Crear producto |
| PUT | `/api/productos/{id}/` | Actualizar producto |
| DELETE | `/api/productos/{id}/` | Eliminar producto |

---

# 🔍 Filtro de Búsqueda

La API permite buscar productos por nombre utilizando parámetros de búsqueda.

## Endpoint

```bash
GET /api/productos/?search=Laptop
```

---

# 📌 Ejemplos JSON

# ✅ Crear Proveedor

## Request

```json
{
    "nombre": "Tech Supplier",
    "correo_contacto": "tech@gmail.com"
}
```

---

## Response

```json
{
    "id": 1,
    "nombre": "Tech Supplier",
    "correo_contacto": "tech@gmail.com"
}
```

---

# ✅ Crear Producto

## Request

```json
{
    "nombre": "Laptop Gamer",
    "precio": 3500.50,
    "stock": 10,
    "proveedor": 1
}
```

---

## Response

```json
{
    "id": 1,
    "nombre": "Laptop Gamer",
    "precio": "3500.50",
    "stock": 10,
    "proveedor": 1,
    "proveedor_nombre": "Tech Supplier"
}
```

---

# ✨ Personalización de Respuesta JSON

Se implementó una personalización en el serializer de productos para mostrar el nombre del proveedor directamente en la respuesta JSON.

## Ejemplo

```json
{
    "id": 1,
    "nombre": "Laptop Gamer",
    "precio": "3500.50",
    "stock": 10,
    "proveedor": 1,
    "proveedor_nombre": "Tech Supplier"
}
```

Esto permite visualizar información relacionada de manera más clara y representa el punto extra solicitado en el proyecto.

---

# 📸 Evidencias del Funcionamiento

# ✅ GET Proveedores

![GET Proveedores](docs/01-get-proveedores.png)

---

# ✅ POST Proveedor

![POST Proveedor](docs/02-post-proveedor.png)

---

# ✅ PUT Proveedor

![PUT Proveedor](docs/03-put-proveedor.png)

---

# ✅ DELETE Proveedor

![DELETE Proveedor](docs/04-delete-proveedor.png)

---

# ✅ GET Productos

![GET Productos](docs/05-get-productos.png)

---

# ✅ POST Producto

![POST Producto](docs/06-post-producto.png)

---

# ✅ PUT Producto

![PUT Producto](docs/07-put-producto.png)

---

# ✅ DELETE Producto

![DELETE Producto](docs/08-delete-producto.png)

---

# ✅ Búsqueda de Productos

![Busqueda Productos](docs/09-search-producto.png)

---

# ✅ Relación Producto - Proveedor

![Relacion Producto Proveedor](docs/10-relacion-producto-proveedor.png)

---

# 🧪 Pruebas Realizadas

Las pruebas fueron realizadas utilizando Postman para validar:

✅ Operaciones CRUD completas  
✅ Respuestas JSON  
✅ Integridad de relaciones  
✅ Funcionamiento de endpoints  
✅ Filtro de búsqueda  
✅ Actualización y eliminación de registros  

---

# 📌 Arquitectura Implementada

El proyecto sigue una arquitectura modular utilizando:

- Models
- Serializers
- Generic Views
- URLs independientes por aplicación
- Relaciones entre modelos
- Django REST Framework

---



# 🔗 Repositorio GitHub

```bash
https://github.com/TU-USUARIO/shopverse_api
```

---

# 👨‍💻 Autor

- Nombre: Chuco Bravo ,Sheyla Rosmery


---

