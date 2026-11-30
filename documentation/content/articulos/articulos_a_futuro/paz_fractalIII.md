---
title: Detectando falsificaciones... ¿con ayuda de fractales? (La rebelión de los fractales III)                
author: Paz Albares Vicente
date: 2026-12-17          
layout: articles
slug: prueba-paz
status: hidden            
category: Matemáticas
tags:                     
  - fractales
  - matemáticas
summary: ¡Bienvenidos a la tercera entrega sobre fractales! Además de aparecer continuamente en la naturaleza, en esta servilleta te contamos cómo los fractales ayudaron a destapar casos de fraude artístico. Acompáñanos a estudiar la huella fractal en la obra del pintor Jackson Pollock.
image: images/paz-fractalIII/banner_fractalesIII.jpeg
certificate: false
---

[TOC]

Jackson Pollock (1912-1956) fue un pintor estadounidense de mediados del siglo XX, y es considerado uno de los máximos representantes del expresionismo abstracto. Fue una figura destacada de la corriente artística del *action painting* (pintura de acción), y se hizo famoso por revolucionar el arte moderno con su nueva técnica del *dripping* (goteo). En lugar de utilizar el pincel de manera tradicional, Pollock colocaba los lienzos directamente en el suelo y dejaba caer, salpicaba o derramaba pintura sobre ellos utilizando palos, pinceles endurecidos o recipientes agujereados. Estas nuevas técnicas daban lugar a composiciones abstractas formadas por numerosas líneas, salpicaduras y ramificaciones que se entrelazaban entre sí, creando estructuras de gran complejidad visual. Estas formas, aparentemente caóticas, presentan patrones que pueden observarse a diferentes escalas, lo que ha despertado el interés por estudiar sus obras desde el punto de vista de la geometría fractal.

En las *napkins* anteriores veíamos cómo [construir un fractal clásico](https://napkinnotes.es/la-rebelion-de-los-fractales-i-y-si-las-dimensiones-tuvieran-decimales) y cómo [jugar con sus dimensiones no enteras](https://napkinnotes.es/la-rebelion-de-los-fractales-i-i-crea-tu-propio-fractal-y-descubre-su-dimension). En esta tercera entrega nos centraremos en ver qué ocurre cuando nuestra mirada matemática analiza los lienzos de este artista e intenta atrapar su firma. Antes de continuar, detengámonos un momento para observar al artista y su obra:

<figure class="nn-article-figure" id="fig-1">
  <img src="{static}/images/paz-fractalIII/fig1.jpeg" alt="Jackson Pollock working on a painting">
  <figcaption>
    Figura 1. Rudy Burckhardt. <em>Jackson Pollock working on a painting</em>, 1950. Jackson Pollock and Lee Krasner papers, circa 1914-1984. <a href="https://www.si.edu/object/jackson-pollock-working-painting:AAADCD_item_3910">Archives of American Art, Smithsonian Institution</a>.
  </figcaption>
</figure>

<figure class="nn-article-figure" id="fig-2">
  <img src="{static}/images/paz-fractalIII/fig2a.jpeg" alt="Number 1A">
  <figcaption>
    Figura 2. Jackson Pollock. <em>Number 1A, 1948</em>, 1948. <a href="https://www.moma.org/collection/works/78699">MoMA, New York</a>. ©Pollock-Krasner Foundation/ARS. Una de las obras más representativas y reconocidas del artista, pertenece a la colección permanente del MoMA.
  </figcaption>
</figure>

<figure class="nn-article-figure" id="fig-3">
  <img src="{static}/images/paz-fractalIII/fig2b.jpeg" 
  alt="Blue Poles">
  <figcaption>
    Figura 3. Jackson Pollock. <em>Blue Poles: Number 11, 1952</em>, 1952. <a href="https://bluepoles.nga.gov.au/artwork/blue-poles/">National Gallery of Australia</a>. ©Pollock-Krasner Foundation/ARS. Adquirida en 1973 por 1.3 millones de dólares australianos de la época (\(\sim\) 2M de dólares estadounidenses), en 2022 su valor estimado superaba los 500 millones de AUD, según el National Museum of Australia.
  </figcaption>
</figure>

## La huella fractal de Pollock

Si observamos los cuadros de Pollock, encontramos una maraña de líneas, salpicaduras y ramificaciones que se entrelazan por todo el lienzo. Y si además miramos a distintas escalas, nos damos cuenta de que estos patrones siguen apareciendo con características similares. No se trata de formas concretas idénticas que se repiten, sino de estructuras que tienen un aspecto parecido al observarlas desde cerca o desde lejos. A esto se le conoce como **autosimilaridad estadística**. Y nuestro instinto matemático ya empieza a decirnos que aquí hay algo fractal.

En 1999, el físico Richard Taylor, junto con Adam Micolich y David Jonas, publicó en la revista *Nature* un artículo titulado "Fractal Analysis of Pollock's Drip Paintings" <a class="nn-cite" href="#taylor">[1]</a>. Este trabajo fue el punto de partida de una serie de investigaciones en las que Taylor y sus colaboradores estudiaron las propiedades matemáticas de las pinturas de Pollock empleando el método de *box-counting* <a class="nn-cite" href="#mandelbrot">[2]</a>, técnica ya conocida en esta revista de nuestras [anteriores servilletas](https://napkinnotes.es/la-rebelion-de-los-fractales-i-i-crea-tu-propio-fractal-y-descubre-su-dimension). Taylor y su equipo filtraron digitalmente los cuadros, aislando cada capa de color, y estudiaron cada una por separado. Tras el análisis, ¡los resultados mostraban que cada capa de color tenía por sí misma una estructura fractal! <a class="nn-cite" href="#taylor_pw99">[3]</a>. Nuestra intuición era acertada. Además, los investigadores se encontraron con otra sorpresa: los datos no seguían una única línea recta en todo el rango de tamaños, sino que aparecían dos pendientes distintas, diferenciadas por una longitud de transición crítica $L_T\sim 1-5\,\text{cm}$ cuyo valor dependía de la pintura y de la capa estudiada, tal y como se muestra en la <a class="nn-cite" href="#fig-4">Figura 4</a>. Es decir, sus obras no tienen una sola dimensión fractal, sino dos, dependiendo de la escala a la que miremos:

- **Escalas grandes ($L>L_T$)**: se obtiene una dimensión fractal alta de aproximadamente $D_L\sim 1.7-2.0$. Esta escala refleja los movimientos amplios del cuerpo del artista desplazándose alrededor del lienzo y lanzando la pintura desde lejos.
- **Escalas pequeñas ($L<L_T$)**: aparece una dimensión fractal menor, $D_D\sim 1.1-1.6$. Este régimen está dominado por la dinámica de la pintura al caer, el goteo libre y las propiedades de dispersión del pigmento sobre el lienzo.

<figure class="nn-article-figure" id="fig-4">
  <img src="{static}/images/paz-fractalIII/fig3.jpeg" alt="Dimension fractal">
  <figcaption>
    Figura 4. Representación gráfica de \(-\log N(L)\) frente a \(\log L\) para las trayectorias del aluminio de la obra <em>Blue Poles: Number 11 (1952)</em> de Jackson Pollock (<a class="nn-cite" href="#fig-3">Fig. 3</a>). \(N(L)\) representa el número de cajas con pintura y \(L\) su tamaño en el método de <em>box-counting</em>, ambos logaritmos están en base 10. En la imagen se observa la presencia de dos pendientes distintas para el aluminio, dando lugar a una \(D_D\sim 1.63\) (rojo) para pequeñas escalas y una \(D_L\sim 1.96\) (azul) a escalas más grandes. La longitud de transición se sitúa en \(L_T\sim 1.8\,\text{cm}\). La dimensión fractal del cuadro en su conjunto es de 1.72 a escalas pequeñas y de 1.98 a escalas de longitud mayores. Figura adaptada de <a class="nn-cite" href="#taylor_pw99">[3]</a>, utilizando la reproducción gráfica publicada en <a href="https://plus.maths.org/fractal-expressionism">Plus Magazine (2000).</a>
  </figcaption>
</figure>

Esta doble estructura demuestra que un cuadro de Pollock no es una simple acumulación aleatoria de manchas. Si alguien salpica pintura al azar sin más, no obtiene este comportamiento bifractal tan marcado. Sus cuadros combinan dos dinámicas diferentes: el movimiento del pintor a gran escala y la propia física del goteo de la pintura.

## La evolución de una firma matemática

Pero el hallazgo de Taylor y su equipo no se quedó ahí. Al analizar decenas de obras de Pollock pintadas en diferentes etapas de su vida, descubrieron que su dimensión fractal no era un número fijo, sino que ¡fue aumentando a lo largo de su carrera! <a class="nn-cite" href="#taylor_sa02">[4]</a> <a class="nn-cite" href="#taylor_neuro11">[5]</a>.

<figure class="nn-article-figure" id="fig-5">
  <img src="{static}/images/paz-fractalIII/fig4.jpeg" alt="Evolución dimension fractal">
  <figcaption>
    Figura 5. Evolución de la dimensión fractal \(D\) de las pinturas de Jackson Pollock entre 1943 y 1953. Cada punto representa el valor de la dimensión fractal calculado para una obra en función de su año de creación. Se distinguen tres etapas: una fase preliminar (1943–1945), una fase de transición (1945–1947), caracterizada por un aumento pronunciado de \(D\), y una fase clásica (1948–1952), en la que el incremento es más gradual. Las imágenes de la derecha muestran reconstrucciones digitales de tres pinturas de Pollock representativas de cada fase. Imagen extraída de <a class="nn-cite" href="#taylor_neuro11">[5]</a>.
  </figcaption>
</figure>

En sus primeros cuadros con la técnica del goteo (alrededor de 1943--1945), los trazos eran más sencillos y dejaban bastante espacio vacío en el lienzo, lo que se traducía en una dimensión fractal cercana a $D \sim 1.1$. Con el paso de los años, a medida que Pollock perfeccionaba su técnica, sus obras se volvieron más complejas, hasta alcanzar valores próximos a $D \sim 1.7$ en sus trabajos más maduros (1950--1952). En 1950, el artista llegó a realizar una pintura sobre vidrio con una dimensión fractal cercana a $D \sim 1.9$, pero decidió descartar la obra porque consideró que había perdido el equilibrio visual y resultaba demasiado recargada <a class="nn-cite" href="#taylor_sa02">[4]</a>. La interpretación de Taylor sugiere que, de algún modo intuitivo, Pollock buscaba mantener sus composiciones en ese rango intermedio de $D \sim 1.1-1.7$, una franja que, curiosamente, coincide con las dimensiones fractales que más abundan en la naturaleza.

## Un Pollock, ¿auténtico o falso?

Es evidente que la técnica de Pollock deja una huella fractal muy específica. Y es precisamente por esto que podemos utilizar esta mirada fractal para analizar sus obras. La prueba de fuego llegó en 2005, cuando Alex Matter anunció el descubrimiento de un conjunto de 32 pinturas atribuidas a Pollock, halladas aproximadamente dos años antes entre las pertenencias de sus padres, en un almacén de Long Island <a class="nn-cite" href="#taylor_prl07">[6]</a>. El hallazgo revolucionó el mundo del arte, pero también despertó muchas dudas sobre su autenticidad.

Para resolver el misterio, la Fundación Pollock-Krasner recurrió a Richard Taylor y a su equipo. Los investigadores analizaron seis de estas pinturas con el mismo método que habían usado con los Pollock auténticos. El resultado fue contundente: ninguna de las seis obras mostraba la firma fractal característica del artista <a class="nn-cite" href="#taylor_prl07">[6]</a>. En algunos casos los puntos no seguían una ley potencial clara, no aparecían las dos pendientes separadas por la longitud crítica, o los valores de las dimensiones fractales no encajaban con la etapa histórica en la que supuestamente habían sido pintadas. Posteriormente, los análisis químicos de los pigmentos confirmaron las sospechas de las matemáticas: varios cuadros contenían pinturas sintéticas que no existían cuando Pollock falleció en 1956. Estos hallazgos zanjaron definitivamente el debate sobre la autenticidad de estas obras.

Sin embargo, la historia no terminó con una victoria absoluta para los fractales. Poco después de publicarse estos resultados, otros físicos, como Katherine Jones-Smith y Harsh Mathur, pusieron en duda que este método sirviera por sí solo como prueba definitiva de autenticidad <a class="nn-cite" href="#js06">[7]</a>. Para demostrarlo, generaron figuras sencillas por ordenador y comprobaron que también podían presentar características de escalado similares a las de Pollock al aplicar el algoritmo de *box-counting*. Además, señalaron que el rango de escalas de los cuadros es limitado y que pequeños cambios en el filtrado de colores podían alterar los resultados.

## Conclusiones

Hoy en día, la comunidad científica coincide en que el análisis fractal no es un arma infalible para autenticar obras de arte. Sin embargo, combinado con estudios químicos o con el criterio de los historiadores del arte, se ha convertido en una herramienta valiosa para detectar falsificaciones. Porque aunque cualquiera pueda lanzar pintura sobre un lienzo, falsificar a mano alzada la huella matemática que Pollock perfeccionó a lo largo de su carrera es más difícil de lo que parece a simple vista.

Si te ha llamado la atención el arte y las pinturas de Pollock, tú también puedes intentar crear tu propia obra con una firma fractal única a través de sitios web como [JacksonPollock.org](https://www.jacksonpollock.org/) (proyecto artístico de Miltos Manetas, 2003).

Y con este artículo damos por finalizadas las entregas sobre fractales. Desde *Napkin Notes* esperamos que os hayan parecido interesantes y nos vemos en la próxima servilleta.

**Disclaimer**: todas las imágenes y gráficas incluidas en este artículo se utilizan con fines educativos y divulgativos. Todas ellas se encuentran debidamente referenciadas, con indicación de la autoría y del titular de los derechos de autor.

## Referencias

<ol class="nn-references">
  <li id="taylor">
    Taylor, R. P., Micolich, A. P., Jonas, D. (1999).
    Fractal analysis of Pollock's drip paintings.
    <em>Nature</em>, <strong>399</strong>, 422.
  </li>

  <li id="mandelbrot">
    Mandelbrot, B. B. (1982).
    <em>The Fractal Geometry of Nature</em>.
    W. H. Freeman and Company, New York.
  </li>

  <li id="taylor_pw99">
    Taylor, R. P., Micolich, A. P., Jonas, D. (1999).
    Fractal expressionism.
    <em>Physics World</em>, <strong>12</strong>(10), 25–28.
  </li>

  <li id="taylor_sa02">
    Taylor, R. P. (2002).
    Order in Pollock's chaos.
    <em>Scientific American</em>, <strong>287</strong>(6), 116–121.
  </li>

  <li id="taylor_neuro11">
    Taylor, R. P., Spehar, B., Van Donkelaar, P., Hagerhall, C. M. (2011).
    Perceptual and physiological responses to Jackson Pollock's fractals.
    <em>Frontiers in Human Neuroscience</em>, <strong>5</strong>, 60.
  </li>

  <li id="taylor_prl07">
    Taylor, R. P., et al. (2007).
    Authenticating Pollock paintings using fractal geometry.
    <em>Pattern Recognition Letters</em>, <strong>28</strong>(6), 695–702.
  </li>

  <li id="js06">
    Jones-Smith, K., Mathur, H. (2006).
    Revisiting Pollock's drip paintings.
    <em>Nature</em>, <strong>444</strong>, E9–E10.
  </li>
</ol>
