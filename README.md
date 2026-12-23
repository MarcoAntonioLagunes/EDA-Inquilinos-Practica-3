# EDA de inquilinos

Análisis exploratorio y limpieza de 12,170 perfiles de personas que buscan compañero de departamento.

## Archivos
- `eda_inquilinos.py`: script reproducible de limpieza y análisis.
- `ds_inquilinos_ruido.csv`: conjunto de datos de la actividad.
- `figuras/`: gráficas generadas por el análisis.
- `PRACTICA_2_Marco_Lagunes.ipynb`: cuaderno con las 20 preguntas de la Práctica 2.

## Ejecución
Instalar dependencias:

```bash
pip install pandas numpy matplotlib
```

Ejecutar:

```bash
python eda_inquilinos.py
```

El script limpia los datos, resume variables numéricas y guarda gráficas en `figuras/`. Incluye la pregunta 21 de la Práctica 3: renta mediana por nivel educativo.

## Fuente
Archivo proporcionado en Moodle: `ds_inquilinos_v3.csv`, conservado con el nombre `ds_inquilinos_ruido.csv` para seguir la estructura solicitada en la guía de la Unidad 3.


## Pregunta 21: Análisis del presupuesto de renta

Se agregó un análisis de la renta mediana según el nivel educativo de los inquilinos. Los resultados se representan mediante una gráfica para facilitar la comparación entre categorías.Practica 3: Pull Request de pregunta 21 fusionado.
Proyecto EDA de inquilinos finalizado para la Practica 3.
