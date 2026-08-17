# Prueba Técnica — Procesamiento de Transacciones (WOMPI)

Script en Python que lee un archivo de transacciones, lo limpia y normaliza, y genera una **vista agregada** de transacciones aprobadas exportada en formato **Parquet**.

## 📋 Descripción

El proceso realiza los siguientes pasos:

1. **Carga** las transacciones desde un archivo `.jsonl` (JSON por líneas).
2. **Limpia duplicados** por `id`.
3. **Normaliza** la columna anidada `payment_method_type`, expandiéndola en columnas planas (con prefijo `payment_method_type_`).
4. **Genera una vista agregada** de las transacciones **aprobadas**, agrupada por:
   - **Día** (fecha de la transacción)
   - **Mes** (nombre en español)
   - **Año**
   - **BIN** (Bank Identification Number)

   Con las siguientes métricas:
   - **Cantidad de transacciones aprobadas**
   - **Monto total aprobado** (`amount_in_cents`)
5. **Exporta** el resultado a un archivo `.parquet`.

## 📁 Archivos de entrada y salida

> **Supuesto:** el archivo de entrada y el de salida **siempre están en la misma carpeta que el script** (`.py`).

| Archivo | Tipo | Descripción |
|---|---|---|
| `transactions_50k.jsonl` | Entrada | Transacciones en formato JSON por líneas |
| `transactions_view.parquet` | Salida | Vista agregada generada por el script |

## 🔧 Requisitos

- **Python 3.12 o 3.13** recomendado (mejor compatibilidad con `pyarrow`).
- Dependencias listadas en `requirements.txt`:

```text
pandas
pyarrow
```

## 🚀 Instalación y ejecución

### 1. Crear y activar el entorno virtual

Crea un entorno virtual (`venv`) para aislar las dependencias del proyecto:

```bash
python -m venv venv
```

Actívalo según tu sistema operativo:

```bash
source venv/bin/activate      # macOS / Linux
```

```bash
venv\Scripts\activate         # Windows
```

Cuando el entorno está activo verás el prefijo `(venv)` en tu terminal. Para desactivarlo:

```bash
deactivate
```

> El entorno virtual (`venv/`) está excluido del repositorio mediante `.gitignore`, por lo que **no se sube a Git**. Cada persona lo recrea localmente con los pasos anteriores.

### 2. Instalar las dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Ejecutar el script

```bash
python transactions_script.py
```

Al finalizar se genera el archivo **`transactions_view.parquet`** en la misma carpeta.

## 📊 Estructura de la vista generada

| Columna | Descripción |
|---|---|
| `Dia` | Fecha de la transacción (día completo) |
| `Mes` | Nombre del mes en español |
| `Año` | Año de la transacción |
| `BIN` | Bank Identification Number |
| `Cantidad_trxs_aprobadas` | Número de transacciones aprobadas |
| `Monto_total_aprobado` | Suma del monto aprobado (en centavos) |

## 📝 Logs

El script usa el módulo `logging` con nivel `INFO`, mostrando el avance en consola:

```
2026-08-17 09:11:11,835 - INFO - Iniciando job - Prueba técnica WOMPI
2026-08-17 09:11:12,120 - INFO - Se cargaron 50000 transacciones correctamente
2026-08-17 09:11:12,340 - INFO - Se limpiaron duplicados de las transacciones
...
```

En caso de error, se registra el traceback completo mediante `logger.exception`.
