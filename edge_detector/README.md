# Detección de bordes

© 2023- F.J. Madrid Cuevas (fjmadrid@uco.es). Universidad de Córdoba. España.

## Objetivos

* Obtener el gradiente lumínico en una escena.
* Calcular percentiles de una distribución de valores.
* Detectar bordes (Percentil, Otsu, Canny y Marr-Hildreth).
* Uso de la transformada de distancia para adelgazar los bordes.
* Calcular métricas usando la matriz de confusión.

## Descripción

En esta práctica trabajamos la detección de bordes en una imagen utilizando dos características principales: el **gradiente lumínico** y el **Laplaciano**.

### Gradiente lumínico
1. Si el radio `r` del filtro gaussiano es mayor que cero, suavizar la imagen de entrada con un filtro gaussiano de tamaño `2*r + 1` (`cv::GaussianBlur`).
2. Calcular las derivadas parciales en `x` e `y` usando el filtro de Sobel (`cv::Sobel`).
3. Calcular la magnitud del gradiente (`cv::magnitude`).

### Laplaciano (LoG)
El Laplaciano (segunda derivada) marca un lado de la transición con signo `+` o `-` y el otro con signo contrario. Tras un filtrado gaussiano opcional (`g_r`), se aplica `cv::Laplacian` con apertura `2*lap_r + 1` (o 1 si `lap_r == 0`) y se buscan los cruces por cero en vecindad 4 (`n_type == 0`) u 8 (`n_type != 0`) con diferencia absoluta `>= threshold`.

### Detectores
* **Detector usando percentil:** Calcula el histograma de magnitudes de gradiente en `[0, maxG)`, obtiene el percentil `th` y umbraliza `gradient >= threshold`.
* **Detector usando Otsu:** Normaliza el gradiente a `[0, 255]` (`CV_8U`) y aplica `cv::threshold` con `cv::THRESH_BINARY + cv::THRESH_OTSU`.
* **Detector de Canny:** Convierte las derivadas `dx`, `dy` a `CV_16SC1`, calcula los umbrales a partir de los percentiles `th1` y `th2` y aplica `cv::Canny(..., true)` (norma L2).
* **Detector de Marr-Hildreth:** Combina el cálculo del Laplaciano (LoG) con la detección de cruces por cero.
* **Thinning:** Adelgazamiento de bordes basado en `cv::distanceTransform` (L2, máscara 5) y dilatación morfológica con elemento estructurante en cruz 3x3.

### Evaluación y Métricas
A partir de una imagen de consenso normalizada al rango `[0, 100]` se genera la imagen Ground-Truth (`GT = C >= min_consensus`), se construye la matriz de confusión 2x2 y se calculan:
* **Sensibilidad:** `TP / (TP + FN)`
* **Precisión:** `TP / (TP + FP)`
* **F1:** `2 * TP / (2 * TP + FP + FN)`

## Evaluación

| Funcionalidad | Puntos (hasta) |
| :--- | :--- |
| `test_common_code` | hasta 5 |
| Prueba del programa `edge_detector` con la imagen `5096.jpg` y su ground-truth `5096_gt.png` comparando métricas y parámetros | hasta 5 |
