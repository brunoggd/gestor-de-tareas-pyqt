# 📋 Gestor de Tareas

Aplicación de escritorio desarrollada en **Python y PyQt** que permite administrar tareas, establecer prioridades y organizar fechas mediante un calendario integrado.

El proyecto cuenta con persistencia de datos mediante **MySQL** y opciones de personalización de la interfaz, incluyendo la posibilidad de alternar entre un tema claro y uno oscuro.

## 🚀 Características

- 📋 **Gestión de tareas:** creación y organización de tareas.
- 🚦 **Sistema de prioridades:** asignación de tres niveles de prioridad:
  - 🟢 Baja
  - 🟡 Media
  - 🔴 Alta
- 🎨 **Identificación visual:** cada prioridad cuenta con un color distintivo para facilitar su reconocimiento.
- 📅 **Calendario integrado:** permite asignar fechas y organizar las tareas.
- 🗄️ **Persistencia con MySQL:** almacenamiento de las tareas para conservar la información entre ejecuciones.
- 🌙 **Temas personalizables:** posibilidad de alternar entre modo claro y modo oscuro.
- 🖥️ **Interfaz gráfica:** desarrollada utilizando PyQt.

## 🛠️ Tecnologías utilizadas

- Python
- PyQt
- MySQL
- SQL

## 🗄️ Base de datos

La aplicación utiliza MySQL para gestionar la persistencia de información, permitiendo almacenar las tareas y recuperar los datos en futuras ejecuciones.

El proyecto contempla la conexión con el servidor y la creación de la base de datos necesaria para su funcionamiento.

## ⚙️ Ejecución

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/brunoggd/gestor-de-tareas-pyqt.git
   ```

2. Ingresar a la carpeta del proyecto:

   ```bash
   cd gestor-de-tareas-pyqt
   ```

3. Instalar las dependencias necesarias:

   ```bash
   pip install PyQt6 mysql-connector-python
   ```

4. Configurar los parámetros de conexión a MySQL según tu entorno.

5. Ejecutar el archivo principal:

   ```bash
   python main.py
   ```

## 🎯 Objetivo del proyecto

Profundizar los conocimientos de Python mediante el desarrollo de una aplicación de escritorio, incorporando conceptos de programación orientada a objetos, interfaces gráficas, conexión con bases de datos relacionales y personalización de componentes visuales.

## 👨‍💻 Autor

**Bruno González**

Estudiante de la Tecnicatura Universitaria en Programación.

[GitHub](https://github.com/brunoggd)
