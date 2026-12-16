---
title: Conservation of Mass and Volume in Aluminium Extrusion
article_id: GEO-02
lang: en
version: '1.2'
author: Enrique Calvo Ordonez
orcid: 0009-0003-8673-1831
article_type: ENGINEERING ARTICLE
seo_title: Conservation of Mass and Volume in Aluminium Extrusion
description: How mass and volume conservation are used to calculate flow rates, extruded
  mass and aluminium profile lengths.
template: eel.html
eel_lang: en
eel_article: true
eel_home: engineering-library/
eel_article_path: engineering-library/geo-02-en/
eel_article_title: Conservation of Mass and Volume in Aluminium Extrusion
eel_pdf: engineering-library/pdf/GEO-02-EN.pdf
eel_alternates:
  en: engineering-library/geo-02-en/
  es: engineering-library/geo-02-es/
license: https://creativecommons.org/licenses/by/4.0/
license_name: CC BY 4.0
---

## Mass and volume: two distinct concepts

Extruding a billet transforms a short, thick piece of aluminium into long profiles of smaller cross-section. Its shape changes, but the amount of aluminium does not: mass is conserved. Volume depends on density.

$$M=\rho V$$

$M$ is mass (kg), $\rho$ is density (kg/m³) and $V$ is volume (m³). In this article we consider ideal conditions: constant density, a filled container, steady extrusion and profiles leaving the die at the same speed. At the end of the cycle, the billet aluminium is divided between the profiles and the butt. With constant density, volume is also conserved.

## Mass balance during extrusion

Imagine a cross-section of aluminium inside the container. The ram pushes metal towards the die. Multiplying the area, metal velocity and density gives the mass of aluminium passing through a section each second.

Billet in the container → Die → Extruded profiles

$$\frac{dM}{dt}=\dot m_{\mathrm{in}}-\sum_i\dot m_{\mathrm{out},i}$$

In this equation, $\dot m$ denotes mass flow rate (kg/s). Accumulated mass changes according to the difference between what enters and what leaves. During steady extrusion, the inlet and outlet mass flow rates are equal:

$$\rho_c A_c v_r=\sum_i \rho_i A_i v_i$$

$A_c$ is the container bore area and $v_r$ is ram speed. $A_i$, $v_i$ and $\rho_i$ are the area, speed and density of each profile; $\rho_c$ is the density of the metal in the container.

## From mass conservation to volume conservation

With a common density, it cancels on both sides of the equation. This gives the volume balance:

$$A_c v_r=\sum_i A_i v_i$$

For a die with $n$ identical exits of area $A_p$:

$$A_c v_r=nA_p v_e$$

Extrusion speed equals ram speed multiplied by the extrusion ratio $R$, as introduced in GEO-01:

$$v_e=R v_r,\qquad R=\frac{A_c}{nA_p}$$

For example, with a 210 mm container, two 500 mm² exits and a ram speed of 5 mm/s, each profile exits at 10.39 m/min. Speed calculations will be developed in KIN-01.

## Material balance for a billet

At the end of a billet extrusion, some aluminium remains in the butt and the rest has been transformed into profiles. The general cycle balance is:

$$M_{\mathrm{billet}}=M_{\mathrm{extruded}}+M_{\mathrm{butt}}+M_{\text{other outlets}}+\Delta M_{\mathrm{inventory}}$$

$\Delta M_{\mathrm{inventory}}$ represents the change in metal retained in the container and die. In our model, subtracting the butt mass from the initial billet mass gives the extruded mass.

![Figure 1. Material balance for the example: the initial billet mass is divided between the butt and the two extruded profiles.](assets/GEO-02-EN-fig1.png)

## A worked example

Consider a billet 203 mm in diameter and 600 mm long, a 210 mm container, a die with two exits of 500 mm² each and a 25 mm thick butt. We use a density of 2,700 kg/m³.

$$A_b=\frac{\pi\times203^2}{4}\approx32{,}365.47\,\mathrm{mm^2}$$

$$A_c=\frac{\pi\times210^2}{4}\approx34{,}636.06\,\mathrm{mm^2}$$

$$V_{\mathrm{billet}}=A_b\times600\approx19.419\,\mathrm{L}$$

$$V_{\mathrm{butt}}=A_c\times25\approx0.866\,\mathrm{L}$$

$$V_{\mathrm{extruded}}=V_{\mathrm{billet}}-V_{\mathrm{butt}}\approx18.553\,\mathrm{L}$$

Multiplying the volumes by the density gives a billet mass of 52.43 kg, a butt mass of 2.34 kg and 50.09 kg of extruded aluminium.

$$52.43\,\mathrm{kg}\approx50.09\,\mathrm{kg}+2.34\,\mathrm{kg}$$

Dividing the extruded volume by the total area of both exits gives the length of each profile:

$$L=\frac{V_{\mathrm{extruded}}}{2A_p}\approx18.55\,\mathrm{m}\quad\text{per exit}$$

To calculate length in millimetres, use volume in mm³ and areas in mm². The billet diameter determines its initial volume; the container bore diameter determines the butt volume after upsetting.

## Applications in extrusion

This principle allows us to calculate extruded aluminium mass, profile lengths, material consumption and flow rates during extrusion. Extruded mass is the gross amount of aluminium leaving the die, before deducting subsequent rejects and trimming losses.

Although actual density varies with temperature and alloy, mass conservation still holds.

Related articles: [GEO-01 — Understanding the Extrusion Ratio](https://pyextrusion.com/engineering-library/geo-01-en/); KIN-01 — Ram Speed and Extrusion Speed Relationships; GEO-03 — Profile Cross-Sectional Area and Linear Weight.
