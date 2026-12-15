# Mini juegos en Python

Aplicación de consola con dos juegos:

- Adivinar un número entre 1 y 100.
- Lanzar entre 1 y 5 dados con diferentes cantidades de caras.

## Requisitos

- Python 3
- `pip`

## Instalación

1. Clona el repositorio:

   ```bash
   git clone https://github.com/RllySaM/Actividad.git
   cd Actividad
   ```

2. Crea y activa un entorno virtual:

   ```bash
   python -m venv .venv
   ```

   En Windows:

   ```bash
   .venv\Scripts\activate
   ```

   En macOS o Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Instala las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

## Ejecución

Desde la raíz del proyecto:

```bash
python src/juegos.py
```

Selecciona una opción del menú:

1. Adivinar el número.
2. Lanzar dados.
3. Salir.

## Estructura

```text
Actividad/
├── data/
├── src/
│   └── juegos.py
├── requirements.txt
└── README.md
```
