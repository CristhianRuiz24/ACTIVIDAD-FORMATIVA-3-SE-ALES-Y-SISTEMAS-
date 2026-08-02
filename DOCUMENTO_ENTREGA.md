# Actividad Formativa 3: Implementación y Evaluación de Filtros Digitales

## Documento de Entrega

### 1. Análisis de la Respuesta en Frecuencia e Impacto en las Señales

El diseño de filtros digitales se fundamenta en la modificación del espectro de frecuencias de una señal mediante una función de transferencia $H(z)$. En esta práctica, se implementó el método IIR utilizando aproximaciones de Butterworth, debido a su característica respuesta de magnitud plana en la banda de paso (*maximally flat*). 

Al aplicar la Transformada Rápida de Fourier (FFT), la señal original muestra claramente picos espectrales en 10 Hz y 50 Hz, inmersos en un piso de ruido de banda ancha.

*   **Filtro Pasa Bajos ($f_c = 20\text{ Hz}$):** La respuesta en frecuencia atenuó significativamente las componentes por encima de 20 Hz. En el dominio de la frecuencia, el pico de 50 Hz desaparece por completo, y en el dominio del tiempo la señal resultante es una onda senoidal limpia y suave que sigue la fundamental de 10 Hz.
*   **Filtro Pasa Altos ($f_c = 30\text{ Hz}$):** La función de este filtro fue rechazar las frecuencias bajas. En el espectro, se observa la eliminación total de la componente de 10 Hz. Sin embargo, en el dominio del tiempo, la onda de 50 Hz recuperada presenta distorsiones debido a que el filtro también permite el paso del ruido blanco de alta frecuencia existente por encima de la frecuencia de corte.
*   **Filtro Pasa Bandas ($40\text{ Hz} - 60\text{ Hz}$):** Este filtro aísla un rango específico del espectro. El impacto en la señal es la recuperación casi perfecta de la componente de 50 Hz, eliminando tanto el ruido de baja frecuencia (incluyendo la onda de 10 Hz) como el ruido de alta frecuencia. En el dominio del tiempo, la gráfica muestra una sinusoide estable y mucho más limpia que la obtenida con el filtro pasa altos.

---

### 2. Informe sobre la Efectividad de los Filtros en el Dominio de la Frecuencia

La efectividad de los filtros se comprobó analizando la magnitud de la transformada de Fourier $|X(f)|$ de las señales procesadas. Los filtros IIR diseñados demostraron una alta eficacia al proporcionar transiciones abruptas en las bandas de rechazo configuradas (*roll-off*) sin introducir rizado en la banda de paso. El uso de la función de filtrado con fase cero (`filtfilt`) garantizó que las señales filtradas no presentaran desfases temporales con respecto a la señal de origen, lo cual es crítico en aplicaciones de tiempo real o procesamiento posterior. La efectividad es evidente al constatar que el filtro pasa bandas logró un SNR (*Signal-to-Noise Ratio*) visiblemente superior en la señal de 50 Hz en comparación con el pasa altos, aislando de manera precisa la energía espectral deseada.

---

### 3. Conclusiones

La implementación de filtros digitales es una herramienta fundamental para el acondicionamiento de señales físicas o datos corrompidos por interferencias electromagnéticas o ruido de instrumentación. Mediante esta actividad se demostró que el dominio de la frecuencia es indispensable para comprender el comportamiento de una señal compleja. Analizar la señal únicamente en el dominio del tiempo resulta insuficiente para identificar y aislar componentes de ruido. La correcta selección de la topología del filtro (Butterworth en este caso) y la definición precisa de las frecuencias de corte permiten recuperar información crítica que de otro modo sería inutilizable, validando la eficacia del procesamiento digital de señales mediante librerías modernas de software.
