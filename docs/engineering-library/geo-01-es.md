---
title: Comprender la relación de extrusión
article_id: GEO-01
lang: es
version: '1.3'
author: Enrique Calvo Ordonez
orcid: 0009-0003-8673-1831
article_type: NOTA TÉCNICA
seo_title: Comprender la relación de extrusión
description: Qué mide la relación de extrusión del aluminio, cómo calcularla y qué
  implica para el proceso.
template: eel.html
eel_lang: es
eel_article: true
eel_home: engineering-library/es/
eel_article_path: engineering-library/geo-01-es/
eel_article_title: Comprender la relación de extrusión
eel_pdf: engineering-library/pdf/GEO-01-ES.pdf
eel_alternates:
  en: engineering-library/geo-01-en/
  es: engineering-library/geo-01-es/
license: https://creativecommons.org/licenses/by/4.0/
license_name: CC BY 4.0
---

## ¿Qué representa la relación de extrusión?

La relación de extrusión describe la reducción geométrica de la sección transversal del metal al pasar a través de una matriz. Es una de las magnitudes fundamentales de la ingeniería de extrusión del aluminio, ya que relaciona la geometría del contenedor de la prensa con la cantidad de metal que sale a través de la matriz.

En la extrusión directa convencional, una vez que el tocho ha ocupado el interior del contenedor, utilizamos la sección interior del contenedor como área de referencia y la suma de las secciones transversales netas de metal de todos los perfiles extruidos simultáneamente como área de salida. Esta es la convención utilizada por PyExtrusion.

## Cálculo de la relación de extrusión

Para un contenedor de sección circular y diámetro interior $D_c$:

$$A_c=\frac{\pi D_c^2}{4}$$

Para n perfiles idénticos, cada uno con una sección transversal neta de metal $A_p$:

$$A_{\mathrm{total}}=n\times A_p$$

Por tanto, la relación de extrusión es:

$$R=\frac{A_c}{A_{\mathrm{total}}}=\frac{\pi D_c^2}{4nA_p}$$

R es adimensional. $D_c$ puede expresarse en milímetros y ambas áreas en mm². Debe utilizarse la misma unidad de superficie en el numerador y en el denominador. Para perfiles de secciones diferentes extruidos simultáneamente, se sustituye $n\times A_p$ por la suma de las secciones netas individuales: $A_{\mathrm{total}}=\sum_i A_i$.

Para calcular la relación de extrusión debe utilizarse la sección transversal neta del perfil y, en el caso de matrices con múltiples salidas, la suma de las secciones de todos los perfiles extruidos simultáneamente.

## Ejemplo de cálculo

Consideremos un contenedor hipotético de 210 mm de diámetro interior y un perfil con una sección neta de metal de 500 mm². Estas dimensiones son ilustrativas: no corresponden a mediciones de producción ni constituyen una recomendación de configuración de matriz.

$$A_c=\frac{\pi\times210^2}{4}\approx34\,636\,\mathrm{mm^2}$$

Con una salida: $A_{\mathrm{total}}=500\,\mathrm{mm^2}$; $R\approx69:1$.

Con dos salidas idénticas: $A_{\mathrm{total}}=1\,000\,\mathrm{mm^2}$; $R\approx35:1$.

Con tres salidas idénticas: $A_{\mathrm{total}}=1\,500\,\mathrm{mm^2}$; $R\approx23:1$.

![Figura 1. Configuraciones esquemáticas de una, dos y tres salidas idénticas. El círculo exterior representa la sección de referencia del contenedor. Esquema propio, no a escala ni plano de fabricación.](assets/GEO-01-ES-fig1.png)

Para un diámetro de contenedor y una sección individual de perfil constantes, duplicar el número de salidas reduce a la mitad la relación geométrica de extrusión. Este resultado matemático no demuestra que las salidas adicionales sean viables ni que la productividad vaya a duplicarse.

## ¿Diámetro del contenedor o diámetro del tocho?

El tocho inicial tiene generalmente un diámetro inferior al diámetro interior del contenedor para permitir su carga. Durante la fase inicial de recalcado, se expande hasta ocupar el interior del contenedor. Por lo tanto, es más exacto utilizar el diámetro del contenedor, ya que, el tocho se deformará partiendo de ese mismo diámetro.

En el ejemplo hipotético de dos salidas, utilizar el diámetro inicial del tocho de 203 mm en lugar del diámetro interior del contenedor de 210 mm daría una relación de 32,37:1 en lugar de 34,64:1. El valor calculado sería aproximadamente un 6,56 % inferior.

La sección inicial del tocho sigue siendo relevante para los cálculos de su masa y longitud.

## Influencia de la relación de extrusión sobre el proceso y el perfil

Cuanto mayor es la RE, mayor es la reducción de sección. Bajo la hipótesis de deformación homogénea y conservación de volumen, la deformación logarítmica axial ideal es $\ln(R)$.

En condiciones comparables, una RE elevada requiere generalmente más trabajo de deformación y mayor presión [2, pp. 21–22; 3, p. 243].

Parte del trabajo plástico se transforma en calor, al que se añade el generado por la fricción interfacial [5, pp. 34–35]. Una RE baja suele reducir la presión y el calor de deformación, pero una reducción insuficiente puede conservar parte de la microestructura de colada y perjudicar las propiedades mecánicas [1, p. 24; 5, p. 42].

Una mayor deformación puede favorecer las propiedades mecánicas del perfil extruido [1, p. 24; 4, p. 311].

![Figura 2. Tendencias cualitativas bajo condiciones comparables; la evolución microestructural y las propiedades dependen de la aleación y del historial termomecánico. Esquema propio de las tendencias descritas en el texto.](assets/GEO-01-ES-fig2.png)

La RE también influye en la zona de metal muerto: para una misma aleación y condiciones de fricción comparables, Saha indica que su semiángulo aumenta con la RE, sin que ello implique necesariamente un mayor volumen de metal muerto [2, pp. 9–10, fig. 1.10]. Este fenómeno se estudiará en otro artículo.

Saha indica intervalos habituales de RE de 10:1 a 35:1 para aleaciones duras y de 10:1 a 100:1 para aleaciones blandas, pero no se pueden considerar como límites industriales [2, p. 22].

La extrudabilidad puede evaluarse mediante la velocidad máxima de extrusión sin grietas en unas condiciones definidas [3, pp. 234–235]. Conviene distinguir esa velocidad máxima admisible de la velocidad de salida calculada por continuidad: para una velocidad del vástago constante, la velocidad ideal de salida aumenta con la RE, pero ello no significa que la velocidad máxima aumente.

La RE es, por tanto, un indicador fundamental de la magnitud de la deformación y un dato de entrada de los modelos de extrusión, pero no basta por sí sola para determinar la presión real, la velocidad máxima, la temperatura de salida o la calidad del producto.

## Referencias y lecturas complementarias

[1] Saha, P. K. (2000). Aluminum Extrusion Technology. ASM International. Capítulo 1, pp. 23–24 (deformación y propiedades mecánicas a baja RE). DOI: [10.31399/asm.tb.aet.9781627083362](https://doi.org/10.31399/asm.tb.aet.9781627083362).

[2] Saha, P. K. (2025). Aluminum Extrusion Technology, Second Edition. ASM International. Capítulo 1, Fundamentals of Extrusion. DOI: [10.31399/asm.tb.aet2.t59420001](https://doi.org/10.31399/asm.tb.aet2.t59420001).

[3] Saha, P. K. (2025). Ibíd. Capítulo 6, Extrusion of Soft- and Medium-Grade Alloys. DOI: [10.31399/asm.tb.aet2.t59420233](https://doi.org/10.31399/asm.tb.aet2.t59420233).

[4] Saha, P. K. (2025). Ibíd. Capítulo 7, Extrusion of Hard Alloys. DOI: [10.31399/asm.tb.aet2.t59420291](https://doi.org/10.31399/asm.tb.aet2.t59420291).

[5] Saha, P. K. (2025). Ibíd. Capítulo 2, Tribology and Thermodynamics in Extrusion. DOI: [10.31399/asm.tb.aet2.t59420025](https://doi.org/10.31399/asm.tb.aet2.t59420025).
