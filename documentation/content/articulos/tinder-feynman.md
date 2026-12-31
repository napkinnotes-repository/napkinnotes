---
title: Tinder, Feynman y las matemáticas de encontrar pareja
author: Duvier Suárez Fontanella
date: 2026-12-31
category: Matemáticas
layout: articles
tags: probabilidad, Richard Feynman, teoría de la decisión, parada óptima, programación dinámica
slug: tinder-feynman-problema-restaurante
summary: Has encontrado a alguien que comparte tus intereses, entiende tus chistes y, contra todo pronóstico, también utiliza LaTeX. La primera cita ha ido bastante bien, sin embargo, al llegar a casa abres Tinder y descubres que todavía quedan cientos de perfiles por explorar. ¿Y si la siguiente persona es aún más compatible? Quizás  este tiene algunas red flags.
status: published
image: images/261228-duvier-feynman-tynder/compatibilidad.png
---

[TOC]

Buscar una alternativa mejor parece razonable. Sin embargo, repetir indefinidamente ese razonamiento resulta algo más problemático, sobre todo si cada nueva cita consume parte del tiempo que podrías dedicar a disfrutar y forjar una relación mas sólida con la anterior.

Richard Feynman se enfrentó a una versión de este dilema a finales de los años setenta. Afortunadamente para la física, su problema no tenía que ver con encontrar pareja, sino con elegir qué comer. La solución que escribió durante un almuerzo acabaría convirtiéndose, décadas después, en objeto de un estudio sobre cómo tomamos decisiones bajo incertidumbre.

# Diez noches y un pequeño problema de optimización

Antes de entrar en las matemáticas, probemos un experimento al que hemos bautizado **Feynman Dating — Love, science & poor decisions**.

El contexto es el siguiente: digamos que te vas de vacaciones y dispones de diez noches para tener citas. Entre los posibles candidatos encontrarás a un astrofísico que necesita espacio, preferiblemente interestelar, una química que exige resultados reproducibles y un investigador posdoctoral que busca algo estable, aunque su contrato probablemente nunca lo sea.

La primera noche conoces a alguien y en las siguientes debes decidir, puedes repetir cita con cualquiera de las personas conocidas o probar suerte con un perfil nuevo. Cada nueva cita revela una puntuación de compatibilidad aleatoria contigo, distribuida uniformemente entre 0 y 100, independiente de las anteriores y constante durante la partida; digamos que es cuán bien te lo pasas con esa persona. Tanto conocer a alguien como repetir con alguien ya conocido consume una noche.

Tu objetivo es pasarlo lo mejor posible durante esa escapada, es decir, conseguir la mayor suma de puntos durante las diez noches. Encontrar a alguien con una compatibilidad de 99 en la última cita puede no servirte de mucho si las nueve anteriores han sido un desastre. También puedes encontrar a alguien la primera noche con el que te la pasas medianamente bien, digamos una compatibilidad de 70; no obstante, asumes que fuera existen personas con las que te la pasarás mejor y sin embargo cuando exploras, la mayoría está por debajo. Vamos, lo típico a lo que se refiere tu amiga cuando dice: "es que las cosas están muy mal ahí afuera". 

**Juega una partida antes de seguir leyendo.** Fíjate en qué momento te cuesta más pulsar el botón de conocer a alguien nuevo. Recuerda, intentar alcanzar la mayor puntuación posible decidiendo si quieres conocer a alguien nuevo o repetir con uno de los anteriores.

<iframe
    src="/interactive/feynman-dating.html"
    width="100%"
    height="540"
    style="border:0; display:block; max-width:680px; margin:auto;"
    loading="lazy"
    title="Feynman Dating Simulator">
</iframe>
*Dispones de diez noches. En cada una puedes conocer a alguien nuevo y descubrir vuestra compatibilidad o repetir una cita anterior. Tu objetivo es maximizar la puntuación acumulada. Al finalizar, podrás comparar tu estrategia con la solución óptima de Feynman. ¿Puede tu intuición sentimental competir con las matemáticas?* 

¿Te fijaste una puntuación mínima desde el principio? ¿La rebajaste al ver que se acababan las noches?

## Todo comenzó en un restaurante

A finales de los setenta, Richard Feynman y su amigo Ralph Leighton almorzaban en el Indra, un restaurante tailandés de Glendale, California. Según la reconstrucción publicada en *PNAS*, Leighton dudaba entre pedir su favorito, el pollo al jengibre, y probar otro plato. Feynman hizo las cuentas y Leighton guardó las hojas manuscritas. Décadas después compartió copias con Michael A. Gottlieb, quien cuenta cómo intentó descifrarlas.<sup><a href="#ref-2">[2]</a></sup> En 2026, Brian Christian, Evan M. Russek y Thomas L. Griffiths publicaron la reconstrucción y un experimento en el que los comensales elegían entre restaurantes de una ciudad.<sup><a href="#ref-1">[1]</a></sup>

<!-- IMAGEN: manuscrito original de Richard Feynman sobre el problema del restaurante. Incluir pie de figura, procedencia, referencia y condiciones de reproducción verificadas. -->
<!-- Antes de insertar la imagen, confirmar con los titulares la autorización para reproducirla por separado. PNAS publica el artículo bajo CC BY-NC-ND 4.0 y acredita la figura 1 por separado. Mientras tanto, mantener el enlace al facsímil de Caltech. -->

![Anotaciones de Richard Feynman](images/261228-duvier-feynman-tynder/pnas.jpg)

*Anotaciones de Richard Feynman. En la primera hoja, según la interpretación recogida por Gottlieb, Feynman compara la calidad $X$ de la primera elección con un umbral $S$ para decidir si repite en la segunda comida. Cortesía de Ralph Leighton. Crédito de imagen: Richard P. Feynman (estate). Christian, Russek y Griffiths, PNAS (2026), fig. 1.*

Cambiando el plato por un perfil y la comida por una cita, la pregunta sigue siendo la misma. La cuestión es que cada vez que pruebas algo nuevo, pagas por averiguar cuánto te gusta con una de las pocas ocasiones que tendrás para disfrutarlo.

## Lo que cuesta averiguar algo

Llamaremos **explorar** a probar una opción nueva y **explotar** a aprovechar lo aprendido. En el juego, si decides repetir, conviene elegir tu mejor cita. Volver a una peor da menos puntos y no te enseña nada.

La puntuación desconocida $X$ es una **variable aleatoria**, una cantidad cuyo resultado depende del azar. Imaginemos que cada perfil se sortea de forma independiente con la misma distribución uniforme continua, dos intervalos de igual longitud tienen la misma probabilidad, es decir tan probable es sacar entre 12 y 17 como entre 90 y 95 dado que ambos intervalos ocupan un 5 % de la escala.

Tras muchísimos sorteos, la media se acercaría a 50 dado que por cada resultado posible a cierta distancia por debajo de 50 hay otro igual de probable a la misma distancia por encima. A ese promedio teórico lo llamamos **esperanza matemática**, y lo escribiremos como $\mathbb E[X]$.

Si la primera noche optienes un 70, entonces explorar la próxima te dará en promedio 20 puntos menos, estos 70 a los que renunciarías son el **coste de oportunidad** de salir con alguien nuevo. Lo que compras con esa renuncia es la posibilidad de mejorar tus próximas noches. Importa, por tanto, cuántas noches quedan y ese es tu **horizonte temporal**.

## La última noche

Imagina que solamente te queda una noche libre y que, entre todas las personas con las que has salido, la mayor compatibilidad ha sido de 70 puntos. Puedes volver a quedar con esa persona y obtener nuevamente 70 puntos o conocer a alguien nuevo, cuya compatibilidad esperada es de 50 puntos según nuestra distribución uniforme, como ya mencionamos. En este caso, por tanto, conviene repetir. 

Sin embargo, si tu mejor cita hubiera obtenido solamente 40 puntos, sería preferible conocer a alguien nuevo. Tenemos así nuestro primer umbral de decisión. Cuando queda una sola salida por debajo de 50 conviene explorar y por encima conviene repetir.

## Con dos noches, un 55 se vuelve interesante

Supongamos ahora que todavía nos quedan dos noches y que nuestra mejor cita tiene una puntuación de 55.

Siguiendo el razonamiento anterior, parecería que deberíamos repetir, pues 55 es superior a la puntuación media de una cita desconocida. Sin embargo, ahora existe una diferencia fundamental. Si descubrimos a alguien mejor esta noche, podremos regresar a esa cita mañana. Comparemos ambas estrategias.

### Repetir las dos noches

Si decidimos regresar a alguien conocido tanto hoy como mañana, nuestra satisfacción acumulada será:

$$
R_{\mathrm{repetir}}=55+55=110.
$$

Es una estrategia segura, sabemos exactamente qué recompensa obtendremos, pero renunciamos a la posibilidad de descubrir algo mejor.

### Explorar hoy y repetir mañana

Si salimos con alguien desconocido esta noche, nuestra satisfacción esperada será de 50 puntos. Al día siguiente tendremos dos posibilidades:

Con una probabilidad del 55 %, la nueva cita será peor que la anterior. En ese caso, regresaremos y salimos nuevamente con nuestro match de 55 puntos. Con una probabilidad del 45 %, descubriremos una cita mejor, cuya puntuación estará comprendida entre 55 y 100. La puntuación media de esas alternativas mejores será:

$$
\frac{55+100}{2}=77.5.
$$

Por tanto, la satisfacción esperada de la segunda noche se obtiene multiplicando la recompensa de cada posibilidad por su correspondiente probabilidad y sumando los resultados:

$$
\langle R_{\mathrm{mañana}}\rangle
=0.55\times55+0.45\times77.5
=65.125.
$$

Sumando las recompensas esperadas de ambas noches, obtenemos:

$$
R_{\mathrm{explorar}}=50+65.125=115.125.
$$

¡Explorar resulta ahora más rentable! Aunque esta noche renunciamos, en promedio, a 5 puntos de satisfacción, la información adquirida nos permite ganar 10.125 puntos adicionales mañana. El balance final es favorable en 5.125 puntos.

Esta es la esencia del problema de Feynman; explorar no solamente proporciona una recompensa inmediata, sino también información que puede mejorar nuestras decisiones futuras.

## Encontrando el nuevo umbral

Podemos repetir el razonamiento anterior para cualquier puntuación conocida, a la que llamaremos b.

Si esta puntuación es igual o superior a 50, sabemos que la última noche siempre convendrá regresar a la cita mejor puntuada descubierta hasta ese momento, y repetir durante las dos noches proporciona:

$$
R_{\mathrm{repetir}}=2b.
$$

Mientras que explorar la primera noche y regresar mañana a la mejor puntuación proporciona, en promedio:

$$
R_{\mathrm{explorar}}
=50+\frac{b}{100}b+
\frac{100-b}{100}\frac{100+b}{2}.
$$

El primer término representa la satisfacción esperada de esta noche. Los dos términos restantes representan las posibles recompensas de mañana, dependiendo de si la nueva cita resulta peor o mejor que la conocida. Simplificando la expresión, obtenemos:

$$
R_{\mathrm{explorar}}=100+\frac{b^2}{200}.
$$

El punto en el que ambas estrategias resultan igualmente rentables se encuentra igualando sus recompensas:

$$
2b=100+\frac{b^2}{200}.
$$

La solución físicamente relevante, comprendida entre 0 y 100, es:

$$
b=200-\sqrt{20000}\approx58.6.
$$

Nuestro nuevo umbral es, por tanto, de 58.6 puntos. Cuando nos quedaba una sola noche, estábamos dispuestos a aceptar un restaurante de 50 puntos. Ahora que tenemos dos, exigimos al menos 58.6. La razón es sencilla. Cuanto más tiempo tenemos por delante, más valiosa resulta la posibilidad de descubrir algo mejor.

## Resolver diez noches empezando por el final

Aunque resulte poco intuitivo, la manera más sencilla de resolver este problema consiste en comenzar por la última noche. Conocida su solución, podemos determinar qué hacer cuando quedan dos noches, después tres y así sucesivamente hasta completar las diez. Esta técnica matemática se conoce como **programación dinámica**.<sup><a href="#ref-3">[3]</a></sup>.

Para determinar cuál es nuestra mejor decisión en cada momento, solamente necesitamos conocer dos cantidades:

- $n$: el número de noches que todavía tenemos disponibles, incluida la de hoy.
- $b$: la mayor compatibilidad descubierta hasta el momento.

Los puntos acumulados anteriormente no influyen en las decisiones futuras, pues ya los hemos conseguido. Tampoco necesitamos recordar todas las citas anteriores, sino únicamente la mejor. Estas dos cantidades definen lo que matemáticamente denominamos el **estado del sistema**.

Introducimos entonces una función $V_n(b)$ que representa la máxima recompensa que podemos esperar acumular durante las noches restantes si seguimos una estrategia óptima. Naturalmente, cuando no quedan noches, tampoco podemos conseguir más puntos, $V_0(b)=0.$

En cualquier otro momento debemos elegir entre dos posibilidades:

- **Repetir:** obtenemos $b$ puntos esta noche y nos quedan otras $n-1$ noches con la misma compatibilidad máxima.
- **Explorar:** obtenemos una compatibilidad desconocida $X$. Si esta supera nuestro récord anterior, tendremos una alternativa mejor para las noches siguientes.

La decisión óptima será aquella que maximice la suma de la recompensa inmediata y las recompensas futuras esperadas. Matemáticamente:

$$
V_n(b)=\max\left\{
\begin{aligned}
&b+V_{n-1}(b),\\
&\mathbb{E}_X\left[X+V_{n-1}(\max(b,X))\right]
\end{aligned}
\right\}.
$$

Esta expresión se conoce como **ecuación de Bellman** y constituye una de las herramientas fundamentales de la teoría de la optimización. La primera línea representa las consecuencias de repetir una cita conocida. La segunda incorpora tanto la incertidumbre de conocer a alguien nuevo como la posibilidad de mejorar nuestras futuras elecciones. La esperanza matemática aparece porque debemos tomar la decisión antes de conocer el resultado de la nueva cita.

Si pudiéramos conocer de antemano nuestra compatibilidad con cada persona, el problema sería mucho más sencillo, aunque probablemente estaríamos hablando de una prestación bastante ambiciosa para Tinder Premium.

## La estrategia de Feynman en una servilleta

Ya tenemos una ecuación que permite resolver el problema noche a noche, pero ¿podemos encontrar una regla general sin necesidad de resolver todas esas ecuaciones?

Para facilitar las cuentas, dividamos las puntuaciones por 100. Así, una compatibilidad de 70 puntos corresponde a $b=0{,}7$, y la puntuación de una nueva cita, $X$, puede tomar cualquier valor entre 0 y 1 con una distribución uniforme.

Supongamos que nos quedan $n$ noches y comparemos dos estrategias:

- **Repetir hasta el final.** Obtendremos una puntuación total de $nb$.
- **Explorar una vez más.** Obtendremos, en promedio, $1/2$ esta noche y podremos repetir nuestra mejor cita durante las $n-1$ noches restantes.

La clave de la segunda estrategia es que una nueva cita puede mejorar nuestro récord de compatibilidad. Si obtenemos una puntuación inferior a $b$, conservamos la mejor opción anterior. Si obtenemos una superior, actualizamos nuestro récord.  El valor esperado de ese nuevo récord se calcula como:

$$
\begin{aligned}
\mathbb E[\max(b,X)]
&=\int_0^b b\,dx+\int_b^1 x\,dx\\
&=\frac{1+b^2}{2}.
\end{aligned}
$$

La primera integral recoge todas las situaciones en las que no mejoramos nuestro récord; la segunda, aquellas en las que descubrimos una compatibilidad superior. Ambas estrategias serán igualmente atractivas cuando sus puntuaciones totales esperadas coincidan:

$$
nb=\frac12+(n-1)\frac{1+b^2}{2}.
$$

Reordenando los términos,

$$
n(1-b)^2=b^2.
$$

Y despejando $b$, encontramos nuestro umbral óptimo:

$$
\boxed{b_n^*=\frac{\sqrt n}{1+\sqrt n}}.
$$

La regla es sorprendentemente sencilla. Si tu mejor compatibilidad está por debajo de este umbral, sigue conociendo gente. Si está por encima, deja de explorar y disfruta de las citas restantes.

### ¿Por qué funciona?

La ventaja esperada de explorar una vez más frente a repetir hasta el final es:

$$
\Delta_n(b)=\underbrace{\frac12-b}_{\text{beneficio inmediato}}
+\underbrace{\frac{n-1}{2}(1-b)^2}_{\text{beneficio futuro}}.
$$

Esta expresión contiene toda la esencia del problema. Explorar puede costarnos puntos esta noche, pero también puede proporcionarnos una mejor compañía para todas las noches siguientes.

A medida que pasan las noches, tenemos menos oportunidades de aprovechar un nuevo descubrimiento. Además, cuanto mejor sea nuestra opción actual, más difícil será encontrar otra que la supere.

Por eso, una vez que repetir se convierte en la mejor decisión, seguirá siéndolo durante el resto de la partida. Y si merece la pena explorar, es preferible hacerlo cuanto antes para disponer de más tiempo para aprovechar cualquier descubrimiento.

Este argumento permite demostrar, mediante inducción, que el umbral obtenido es óptimo incluso cuando tenemos la posibilidad de explorar varias veces consecutivas.<sup><a href="#ref-1">[1]</a></sup>

| Noches restantes | Compatibilidad mínima para dejar de explorar |
|---:|---:|
| 100 | 90,9 % |
| 20 | 81,7 % |
| 9 | 75,0 % |
| 5 | 69,1 % |
| 4 | 66,7 % |
| 2 | 58,6 % |
| 1 | 50,0 % |

Volvamos a nuestra primera cita, aquella con una compatibilidad de 70 puntos. Si todavía nos quedan nueve noches, conviene seguir explorando. Si solamente nos quedan cuatro, conviene repetir.

**La persona no ha cambiado. Lo que ha cambiado es el tiempo del que disponemos para encontrar una alternativa mejor y disfrutar de ella.**

## Cuando la suerte tiene otra distribución

Hasta ahora hemos supuesto que todas las puntuaciones de compatibilidad son igualmente probables. Sin embargo, la realidad podría ser bastante menos generosa, quizá las citas mediocres sean frecuentes y las extraordinarias, una rareza estadística. Afortunadamente, podemos generalizar nuestra estrategia. Para cualquier distribución de probabilidad conocida, con resultados independientes y compatibilidades que permanecen constantes, el umbral óptimo viene determinado por:

$$
nb=\mathbb E[X]+(n-1)\mathbb E[\max(b,X)].
$$

La diferencia es que ahora debemos calcular los valores esperados utilizando las probabilidades de cada resultado.<sup><a href="#ref-1">[1]</a></sup> Imagina dos escenarios en los que la compatibilidad media de una nueva cita es de 58 puntos:

- En el primero, todas las citas tienen una compatibilidad de 58.
- En el segundo, el 80 % tiene una compatibilidad de 50 y el 20 % de 90.

Aunque ambos escenarios tienen la misma media, explorar resulta más interesante en el segundo. Si tu récord es de 70 puntos, solamente en este escenario existe la posibilidad de mejorarlo. **La incertidumbre también puede tener valor**, siempre que podamos conservar los buenos descubrimientos y evitar repetir los malos.

¿Qué ocurre si tampoco conocemos las probabilidades o si la calidad de una misma opción cambia cada vez que la elegimos?

Entramos entonces en el terreno del **problema del bandido multibrazo** (*multi-armed bandit*).<sup><a href="#ref-4">[4]</a></sup>. Su nombre proviene de las máquinas tragaperras: disponemos de varias máquinas con premios aleatorios y debemos descubrir cuáles son las más rentables mientras intentamos maximizar nuestras ganancias.

Esta misma tensión entre aprender y aprovechar lo aprendido constituye uno de los fundamentos del **aprendizaje por refuerzo** (*reinforcement learning*), donde, además, nuestras decisiones pueden modificar el entorno y las oportunidades disponibles en el futuro.<sup><a href="#ref-5">[5]</a></sup>


## ¿Somos buenos los humanos tomando decisiones?

Una cosa es encontrar la estrategia óptima sobre una servilleta y otra muy distinta es descubrir cómo decidimos los seres humanos.

Para investigarlo, Christian, Russek y Griffiths (2026) realizaron un experimento con 2 520 participantes. Cada uno debía resolver una versión del problema de Feynman durante una estancia de 7, 14 o 28 noches, bajo cuatro distribuciones de probabilidad diferentes.<sup><a href="#ref-1">[1]</a></sup>

Los investigadores encontraron algo interesante. Aunque el umbral óptimo sigue una curva, el comportamiento humano podía describirse mediante una regla mucho más sencilla: **un umbral que disminuye linealmente con la proporción de noches restantes**.

En otras palabras, comenzamos siendo exigentes y vamos reduciendo nuestras expectativas conforme se acerca el final.

Pero ¿cuánto perdemos al utilizar esta simplificación?

![Comparación entre las estrategias óptimas y las estrategias humanas](/images/261228-duvier-feynman-tynder/pnas-plot.jpg)

*Comparación de las puntuaciones acumuladas para distintas estrategias, distribuciones de probabilidad y duraciones de la estancia. Las barras representan la solución óptima, distintas aproximaciones lineales y los resultados experimentales de los participantes, estos últimos con intervalos de confianza del 95 %. Fuente: figura 4 de Christian, Russek y Griffiths (2026), PNAS.<sup><a href="#ref-1">[1]</a></sup>  Licencia CC BY-NC-ND 4.0.*

Como podemos observar en la figura, las estrategias lineales óptimas apenas se distinguen de la solución matemática exacta. Incluso las reglas lineales deducidas del comportamiento de los participantes consiguen puntuaciones esperadas relativamente próximas al óptimo, aunque las decisiones individuales presentan una mayor variabilidad.

Estas reglas simplificadas reciben el nombre de **heurísticas**, digamos que son atajos que nos permiten tomar decisiones razonablemente buenas sin necesidad de realizar cálculos complicados.

Aquí aparece un concepto fundamental de la ciencia cognitiva, la **racionalidad limitada**. Nuestro tiempo, información y capacidad de cálculo son recursos finitos. Encontrar la decisión perfecta también tiene un coste, y en ocasiones resulta más eficiente conformarse con una buena aproximación.

Al fin y al cabo, tampoco queremos pasar toda la cita resolviendo ecuaciones de Bellman.

## Lo que se queda fuera de la servilleta

Elegir entre explorar y repetir es un dilema que trasciende los restaurantes y las aplicaciones de citas. Está presente cuando un astrónomo decide hacia dónde apuntar su telescopio, cuando buscamos trabajo o cuando nos preguntamos si merece la pena abandonar lo conocido por algo todavía incierto.

La realidad, por supuesto, es más compleja que nuestro modelo. Las oportunidades desaparecen, las preferencias evolucionan y no todas las decisiones son reversibles. En el amor, además, repetir también es una forma de explorar, pues nunca terminamos de conocer a la otra persona. **Quizá sea esa la variable que faltaba en la servilleta de Feynman.**

---

## Referencias

<ol class="nn-references">
  <li id="ref-1">
    B. Christian, E. M. Russek y T. L. Griffiths, <em>Resolving Feynman’s Restaurant Problem Reveals Optimal Solutions and Human Strategies</em>, Proceedings of the National Academy of Sciences <strong>123</strong>, e2509612123 (2026). <a href="https://doi.org/10.1073/pnas.2509612123" target="_blank" rel="noopener noreferrer">https://doi.org/10.1073/pnas.2509612123</a>
  </li>

  <li id="ref-2">
    M. A. Gottlieb, <em>Feynman’s Restaurant Problem Revealed</em>, The Feynman Lectures on Physics, California Institute of Technology. <a href="https://www.feynmanlectures.caltech.edu/info/other/Feynmans_Restaurant_Problem_Revealed.html" target="_blank" rel="noopener noreferrer">Consultar el manuscrito original y su interpretación.</a>
  </li>

  <li id="ref-3">
    R. Bellman, <em>Dynamic Programming</em>, Science <strong>153</strong>, 34–37 (1966). <a href="https://doi.org/10.1126/science.153.3731.34" target="_blank" rel="noopener noreferrer">https://doi.org/10.1126/science.153.3731.34</a>
  </li>

  <li id="ref-4">
    T. Lattimore y C. Szepesvári, <em>Bandit Algorithms</em>, Cambridge University Press (2020). <a href="https://doi.org/10.1017/9781108571401" target="_blank" rel="noopener noreferrer">https://doi.org/10.1017/9781108571401</a>
  </li>

  <li id="ref-5">
    R. S. Sutton y A. G. Barto, <em>Reinforcement Learning: An Introduction</em>, segunda edición, MIT Press (2018). <a href="https://mitpress.mit.edu/9780262039246/reinforcement-learning/" target="_blank" rel="noopener noreferrer">https://mitpress.mit.edu/9780262039246/reinforcement-learning/</a>
  </li>

  <li id="ref-6">
    H. A. Simon, <em>A Behavioral Model of Rational Choice</em>, The Quarterly Journal of Economics <strong>69</strong>, 99–118 (1955). <a href="https://doi.org/10.2307/1884852" target="_blank" rel="noopener noreferrer">https://doi.org/10.2307/1884852</a>
  </li>
</ol>
