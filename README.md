# Implementación y Evaluación de Filtros Digitales

Este repositorio contiene la implementación de filtros digitales (pasa bajos, pasa altos y pasa bandas) desarrollados en Python como parte de la Actividad Formativa 3.

## Propósito del Código
El objetivo principal es demostrar el diseño y la aplicación de filtros digitales IIR (Butterworth) sobre una señal compuesta contaminada con ruido blanco. El script genera la señal, aplica los filtros correspondientes para aislar rangos de frecuencia específicos y visualiza los resultados tanto en el dominio del tiempo como en el dominio de la frecuencia mediante la Transformada Rápida de Fourier (FFT).

## Tecnologías Utilizadas
* **Python 3**
* **NumPy:** Generación y manipulación de arreglos numéricos.
* **SciPy:** Módulo `scipy.signal` para el diseño de filtros y `scipy.fft` para el análisis espectral.
* **Matplotlib:** Visualización de señales.

## Estructura del Script
1. **Definición de la señal de entrada:** Se crea una señal sumando dos ondas senoidales de 10 Hz y 50 Hz, agregando ruido aleatorio gaussiano.
2. **Diseño de los filtros:** Se diseñan tres filtros Butterworth de orden 5:
   * Pasa bajos: frecuencia de corte en 20 Hz.
   * Pasa altos: frecuencia de corte en 30 Hz.
   * Pasa bandas: ancho de banda entre 40 Hz y 60 Hz.
3. **Aplicación:** Se filtran las señales usando la función `filtfilt` para mantener una fase cero.
4. **Visualización:** El código genera una gráfica dividida en 8 subplots, comparando el estado de la señal antes y después del filtrado en ambos dominios (tiempo y frecuencia).

## Resultado Visual

![Gráfica de Filtros Digitales](grafica_filtros.png)

## Cómo ejecutar
Ejecuta el script directamente desde la terminal o un entorno virtual teniendo instaladas las dependencias:
```bash
pip install numpy scipy matplotlib
python filtros_digitales.py
```
