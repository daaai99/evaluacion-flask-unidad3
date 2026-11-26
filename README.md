# Evaluación Unidad Nº3: Desarrollo Web con Flask
**Institución:** Iplacex - Escuela de Informática y Telecomunicaciones  
**Asignatura:** Diseño Web / Programación Web  
**Estudiante:** Dai Isidora  

---

## 📌 Descripción del Proyecto

Aplicación web desarrollada en Python con el framework Flask, correspondiente a la Evaluación de la Unidad N°3. La aplicación cuenta con un menú principal interactivo que da acceso a dos ejercicios prácticos que demuestran el uso de rutas, renderizado de plantillas con Jinja2, bloques de herencia, formularios HTML con métodos GET y POST, procesamiento de datos en Python y persistencia en memoria.

---

## 🚀 Estructura del Proyecto

```text
Dai Prueba web  Python/
│
├── static/
│   └── css/
│       └── estilos.css           # Hoja de estilos CSS personalizada
│
├── templates/
│   ├── base.html                 # Plantilla base con bloques Jinja2
│   ├── index.html                # Menú principal con 2 botones de acceso
│   ├── ejercicio1.html           # Formulario de notas y cálculo de promedio
│   └── ejercicio2.html           # Formulario de comparación de nombres
│
├── main.py                       # Controlador principal Flask (rutas y lógica)
├── requirements.txt              # Dependencias del proyecto
├── enlace_github.txt             # Enlace al repositorio GitHub (entrega Blackboard)
├── pauta_autoevaluacion.txt      # Pauta de autoevaluación completada
└── README.md                     # Documentación general
```

---

## 📋 Funcionalidades Implementadas

### 1. Menú Principal (`/`)
* Interfaz con dos botones estilizados mediante CSS para navegar a cada uno de los ejercicios.

### 2. Ejercicio 1 - Formulario de Notas (`/ejercicio1`)
* Formulario que recibe 3 notas (rango 10 a 70) y un porcentaje de asistencia (0 a 100).
* Calcula el promedio de las tres notas.
* Determina el estado del estudiante:
  * **APROBADO**: Si el promedio es mayor o igual a 40 **Y** la asistencia es mayor o igual a 75%.
  * **REPROBADO**: En cualquier otro caso.
* Muestra el promedio y el estado resultante tal como se solicita en la pauta de evaluación.

### 3. Ejercicio 2 - Comparación de Nombres (`/ejercicio2`)
* Formulario que recibe 3 nombres diferentes.
* Procesa los datos en Python calculando la longitud de caracteres de cada nombre mediante `len()`.
* Determina el nombre con mayor cantidad de caracteres y despliega el mensaje exacto:
  * `El nombre con mayor cantidad de caracteres es : [Nombre]`
  * `El nombre tiene : [N] caracteres`

---

## ⚙️ Instrucciones de Instalación y Ejecución

1. Clonar el repositorio o descomprimir los archivos del proyecto.
2. Crear y activar un entorno virtual (opcional pero recomendado):
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   ```
3. Instalar las dependencias necesarias:
   ```bash
   pip install -r requirements.txt
   ```
4. Ejecutar el servidor de desarrollo:
   ```bash
   python main.py
   ```
5. Abrir el navegador e ingresar a:
   [http://127.0.0.1:5000](http://127.0.0.1:5000)
