# HAMLog Converter 1.0

## Descripción

HAMLog Converter es una aplicación diseñada para radioaficionados que permite convertir archivos de registro HAM Log en formato CSV al formato ADIF estándar.

El programa facilita la preparación de registros de contactos (QSOs) para ser utilizados en programas de gestión de logs y plataformas compatibles con ADIF.

---

## Características principales

- Conversión de archivos CSV a ADIF.
- Compatibilidad con formato ADIF 3.1.4.
- Obtención automática del campo OPERATOR desde el archivo CSV.
- Validación de columnas requeridas.
- Detección de datos incompletos.
- Limpieza y normalización automática de información.
- Interfaz gráfica sencilla y fácil de utilizar.

---

## Formato de entrada requerido

El archivo CSV debe contener las siguientes columnas:
CALL
OPERATOR
QSO_DATE
TIME_ON
FREQ
BAND
MODE
RST_SNT
RST_RCVD


Ejemplo:

| CALL | OPERATOR | QSO_DATE | TIME_ON | BAND | MODE |
|---|---|---|---|---|---|
| KP4ABC | WP4TZY | 20260720 | 143500 | 20M | FT8 |

---

## Funcionamiento

1. Seleccione el archivo CSV del registro HAM Log.
2. Presione el botón **Convertir a ADIF**.
3. Seleccione la ubicación donde desea guardar el archivo `.adi`.
4. El programa generará un archivo compatible con ADIF.

---

## Validaciones

HAMLog Converter verifica:

- Que todas las columnas necesarias existan.
- Que los campos importantes no estén vacíos.
- Que los datos sean limpiados antes de generar el archivo ADIF.

Si encuentra un problema, mostrará un mensaje indicando la causa.

---

## Información del programa

**Nombre:** HAMLog Converter  
**Versión:** 1.0  
**Desarrollador:** WP4TZY  

---

## Tecnologías utilizadas

- Python
- Tkinter
- Pandas

---

## Compatibilidad

Preparado para funcionar en:

- macOS
- Windows

---

## Licencia

Proyecto desarrollado para facilitar la gestión de registros de radioaficionados y la conversión de formatos de log.