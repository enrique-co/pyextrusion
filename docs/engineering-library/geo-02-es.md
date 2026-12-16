---
title: Conservación de masa y volumen en la extrusión de aluminio
article_id: GEO-02
lang: es
version: '1.2'
author: Enrique Calvo Ordonez
orcid: 0009-0003-8673-1831
article_type: ARTÍCULO TÉCNICO
seo_title: Conservación de masa y volumen en la extrusión de aluminio
description: Cómo aplicar la conservación de masa y volumen al cálculo del caudal,
  la masa extruida y la longitud de los perfiles de aluminio.
template: eel.html
eel_lang: es
eel_article: true
eel_home: engineering-library/es/
eel_article_path: engineering-library/geo-02-es/
eel_article_title: Conservación de masa y volumen en la extrusión de aluminio
eel_pdf: engineering-library/pdf/GEO-02-ES.pdf
eel_alternates:
  en: engineering-library/geo-02-en/
  es: engineering-library/geo-02-es/
license: https://creativecommons.org/licenses/by/4.0/
license_name: CC BY 4.0
---

## Masa y volumen: dos conceptos distintos

Al extruir un tocho, transformamos una pieza corta y gruesa en perfiles largos y de menor sección. Cambia su forma, pero no la cantidad de aluminio: la masa se conserva. El volumen depende de la densidad.

$$M=\rho V$$

$M$ es la masa (kg), $\rho$ la densidad (kg/m³) y $V$ el volumen (m³). Para este artículo consideramos unas condiciones ideales: densidad constante, contenedor lleno, extrusión estable y perfiles que salen a la misma velocidad. Al final del ciclo, el aluminio del tocho se reparte entre los perfiles y el culote. Con densidad constante, también se conserva el volumen.

## Balance de masa durante el proceso

Imaginemos una sección del aluminio dentro del contenedor. El vástago empuja el metal hacia la matriz. Podemos calcular cuánto aluminio pasa por una sección cada segundo multiplicando su área, la velocidad del metal y su densidad.

Tocho en el contenedor → Matriz → Perfiles extruidos

$$\frac{dM}{dt}=\dot m_{\mathrm{entrada}}-\sum_i\dot m_{\mathrm{salida},i}$$

En esta ecuación, $\dot m$ representa el caudal másico (kg/s). La masa acumulada cambia según la diferencia entre lo que entra y lo que sale. Durante la extrusión estable, el caudal másico de entrada es igual al de salida:

$$\rho_c A_c v_r=\sum_i \rho_i A_i v_i$$

$A_c$ es la sección del contenedor y $v_r$ la velocidad del vástago. $A_i$, $v_i$ y $\rho_i$ son la sección, velocidad y densidad de cada perfil; $\rho_c$ es la densidad del metal en el contenedor.

## De la conservación de masa a la conservación de volumen

Al utilizar una densidad común, esta se cancela en ambos lados de la ecuación. Obtenemos el balance de volumen:

$$A_c v_r=\sum_i A_i v_i$$

Para una matriz de $n$ salidas idénticas de sección $A_p$:

$$A_c v_r=nA_p v_e$$

La velocidad de extrusión es la velocidad del vástago multiplicada por la relación de extrusión $R$, como vimos en GEO-01:

$$v_e=R v_r,\qquad R=\frac{A_c}{nA_p}$$

Por ejemplo, con un contenedor de 210 mm, dos salidas de 500 mm² y un vástago que avanza a 5 mm/s, cada perfil sale a 10,39 m/min. Desarrollaremos el cálculo de velocidades en KIN-01.

## Balance de material de un tocho

Al finalizar la extrusión de un tocho, una parte del aluminio queda en el culote y el resto se ha transformado en perfiles. El balance general de un ciclo es:

$$M_{\mathrm{tocho}}=M_{\mathrm{extruido}}+M_{\mathrm{culote}}+M_{\text{otras salidas}}+\Delta M_{\mathrm{inventario}}$$

$\Delta M_{\mathrm{inventario}}$ representa la variación de metal retenido en el contenedor y la matriz. En nuestro modelo, basta con restar el culote a la masa inicial del tocho para obtener la masa extruida.

![Figura 1. Balance de material del ejemplo: la masa inicial del tocho se reparte entre el culote y los dos perfiles extruidos.](assets/GEO-02-ES-fig1.png)

## Ejemplo de cálculo

Tomemos un tocho de 203 mm de diámetro y 600 mm de longitud, un contenedor de 210 mm, una matriz de dos salidas de 500 mm² cada una y un culote de 25 mm de espesor. Utilizaremos una densidad de 2 700 kg/m³.

$$A_b=\frac{\pi\times203^2}{4}\approx32\,365{,}47\,\mathrm{mm^2}$$

$$A_c=\frac{\pi\times210^2}{4}\approx34\,636{,}06\,\mathrm{mm^2}$$

$$V_{\mathrm{tocho}}=A_b\times600\approx19{,}419\,\mathrm{L}$$

$$V_{\mathrm{culote}}=A_c\times25\approx0{,}866\,\mathrm{L}$$

$$V_{\mathrm{extruido}}=V_{\mathrm{tocho}}-V_{\mathrm{culote}}\approx18{,}553\,\mathrm{L}$$

Multiplicando los volúmenes por la densidad, obtenemos 52,43 kg de tocho, 2,34 kg de culote y 50,09 kg de aluminio extruido.

$$52{,}43\,\mathrm{kg}\approx50{,}09\,\mathrm{kg}+2{,}34\,\mathrm{kg}$$

Dividiendo el volumen extruido entre la sección total de las dos salidas, obtenemos la longitud de cada perfil:

$$L=\frac{V_{\mathrm{extruido}}}{2A_p}\approx18{,}55\,\mathrm{m}\quad\text{por salida}$$

Para calcular la longitud en milímetros, utilizamos el volumen en mm³ y las secciones en mm². El diámetro del tocho determina su volumen inicial; el del contenedor, el volumen del culote después del recalcado.

## Aplicaciones en la extrusión

Este principio nos permite calcular la masa de aluminio extruido, la longitud de los perfiles, el consumo de material y los caudales durante la extrusión. La masa extruida es la cantidad bruta de aluminio que sale de la matriz, antes de descontar los rechazos y recortes posteriores.

Aunque la densidad real varía con la temperatura y la aleación, la conservación de masa sigue siendo válida.

Artículos relacionados: [GEO-01 — Comprender la relación de extrusión](https://pyextrusion.com/engineering-library/geo-01-es/); KIN-01 — Relación entre velocidad del vástago y velocidad de extrusión; GEO-03 — Sección transversal y peso por metro.
