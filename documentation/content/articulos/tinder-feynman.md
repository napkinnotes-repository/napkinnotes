---
title: Tinder, Feynman y las matemáticas de encontrar pareja
subtitle: ¿Cuánto vale una cita más cuando solo te quedan diez noches?
author: Duvier Suárez-Fontanella
date: 2026-12-22
category: Matemáticas
tags: probabilidad, Richard Feynman, teoría de la decisión, parada óptima, programación dinámica
slug: tinder-feynman-problema-restaurante
summary: Diez noches, una buena cita y cientos de perfiles por descubrir. El problema del restaurante de Feynman nos enseña a calcular cuándo compensa seguir buscando.
status: hidden
---

Has encontrado a alguien que comparte tus intereses, entiende tus chistes y, contra todo pronóstico, también utiliza LaTeX. La primera cita ha ido bastante bien, sin embargo, al llegar a casa abres Tinder y descubres que todavía quedan cientos de perfiles por explorar. ¿Y si la siguiente persona es aún más compatible? Quizás  este tiene algunas red flags

Buscar una alternativa mejor parece razonable. Repetir indefinidamente ese razonamiento resulta algo más problemático, sobre todo si cada nueva cita consume parte del tiempo que podrías dedicar a disfrutar de las anteriores.

Richard Feynman se enfrentó a una versión de este dilema a finales de los años setenta. Afortunadamente para la física, su problema no tenía que ver con encontrar pareja, sino con elegir qué comer. La solución que escribió durante un almuerzo acabaría convirtiéndose, décadas después, en objeto de un estudio sobre cómo tomamos decisiones bajo incertidumbre.

# Diez noches y un pequeño problema de optimización

Antes de entrar en las matemáticas, probemos un experimento al hemos bautizado **Feynman Dating — Love, science & poor decisions**.

El contexto es el siguiente, digamos que dispones de diez noches para tener citas. Entre los posibles candidatos encontrarás a un astrofísico que necesita espacio, preferiblemente interestelar, una química que exige resultados reproducibles y un investigador posdoctoral que busca algo estable, aunque su contrato probablemente nunca lo sea.

La primera noche conoces a alguien nuevo y en las siguientes puedes repetir una cita con cualquiera de las personas conocidas o probar suerte con un perfil desconocido. Cada nueva cita revela una puntuación de compatibilidad aleatoria, distribuida uniformemente entre 0 y 100, independiente de las anteriores y constante durante la partida, digamos que es cuan bien te lo pasas con esa persona. Tanto conocer a alguien como repetir consume una noche.

Tu objetivo es pasartelo lo mejor posible durante esa escapada es decir conseguir la mayor suma de puntos durante las diez noches. Encontrar a alguien con una compatibilidad de 99 en la última cita puede no servirte de mucho si las nueve anteriores han sido un desastre. Tambien puedes encontrar con alguien la primera noche con el que te la pasas medianamente bien, digamos un 70, pero asumes que fuera seguro existen personas con las que te la pasaras mejor, sin embargo la mayoría esta por debajo, vamos lo típico a lo que se refiere tu amiga cuando dice es que las cosas están muy mal ahí afuera. 

**Juega una partida antes de seguir leyendo.** Fíjate en qué momento te cuesta más pulsar el botón de conocer a alguien nuevo.

<iframe
    src="/interactive/feynman-dating.html"
    width="100%"
    height="540"
    style="border:0; display:block; max-width:680px; margin:auto;"
    loading="lazy"
    title="Feynman Dating Simulator">
</iframe>

¿Te fijaste una puntuación mínima desde el principio? ¿La rebajaste al ver que se acababan las noches? Si prefieres jugar en papel, anota un 70 como resultado de la primera cita. Nos quedan nueve noches para averiguar si merece la pena repetir.

## Todo comenzó en un restaurante

A finales de los setenta, Richard Feynman y su amigo Ralph Leighton almorzaban en el Indra, un restaurante tailandés de Glendale, California. Según la reconstrucción publicada en *PNAS*, Leighton dudaba entre pedir su favorito, el pollo al jengibre, y probar otro plato. Feynman hizo las cuentas. Nunca publicó el análisis.

Leighton guardó las hojas. Décadas después compartió copias con Michael A. Gottlieb, quien [cuenta cómo intentó descifrarlas](https://www.feynmanlectures.caltech.edu/info/other/Feynmans_Restaurant_Problem_Revealed.html). En 2026, Brian Christian, Evan M. Russek y Thomas L. Griffiths publicaron [la reconstrucción y un experimento](https://doi.org/10.1073/pnas.2509612123) en el que los comensales elegían entre restaurantes de una ciudad.

<!-- IMAGEN: manuscrito original de Richard Feynman sobre el problema del restaurante. Incluir pie de figura, procedencia, referencia y condiciones de reproducción verificadas. -->
<!-- Antes de insertar la imagen, confirmar con los titulares la autorización para reproducirla por separado. PNAS publica el artículo bajo CC BY-NC-ND 4.0 y acredita la figura 1 por separado. Mientras tanto, mantener el enlace al facsímil de Caltech. -->

*Anotaciones de Richard Feynman. En la primera hoja, según la interpretación recogida por Gottlieb, Feynman compara la calidad $X$ de la primera elección con un umbral $S$ para decidir si repite en la segunda comida. Cortesía de Ralph Leighton. Crédito de imagen: Richard P. Feynman (estate). Christian, Russek y Griffiths, PNAS (2026), fig. 1.*

Cambia el plato por un perfil y la comida por una cita. La pregunta sigue intacta. Cada vez que pruebas algo nuevo, pagas por averiguar cuánto te gusta con una de las pocas ocasiones que tendrás para disfrutarlo.

## Lo que cuesta averiguar algo

Llamaremos **explorar** a probar una opción nueva y **explotar** a aprovechar lo aprendido. En el juego, si decides repetir, conviene elegir tu mejor cita. Volver a una peor da menos puntos y no te enseña nada.

La puntuación desconocida $X$ es una **variable aleatoria**, una cantidad cuyo resultado depende del azar. Imaginemos que cada perfil se sortea de forma independiente con la misma distribución uniforme continua, dos intervalos de igual longitud tienen la misma probabilidad, es decir tan probable sacar entre 12 y 17 como entre 90 y 95. Ambos intervalos ocupan un 5 % de la escala.

Tras muchísimos sorteos, la media se acercaría a 50. Por cada resultado posible a cierta distancia por debajo de 50 hay otro igual de probable a la misma distancia por encima. A ese promedio teórico lo llamamos **esperanza matemática**, y lo escribimos $\mathbb E[X]$.

Si ya tienes un 70, explorar te dará en promedio 20 puntos menos esta noche. Los 70 a los que renuncias son el **coste de oportunidad** de salir con alguien nuevo. Lo que compras con esa renuncia es la posibilidad de mejorar tus próximas noches. Importa, por tanto, cuántas quedan. Ese es tu **horizonte temporal**.

## La última noche

Con un 70 conocido, puedes cobrar 70 o probar suerte por una media de 50. Repite. Con un 40, explora. Puede salir un 3 y arruinarte la velada, pero si jugaras muchas partidas en esas condiciones ganarías, en promedio, 10 puntos más explorando.

Ya tenemos un **umbral**. Por debajo de 50 exploras, por encima repites y en 50 empatas en promedio. Es el caso de las dos comidas de Feynman una vez que ya te has comido la primera.

## Con dos noches, un 55 se vuelve interesante

Si repites hoy, mañana seguirás teniendo un 55. Ya sabemos que la última noche lo aceptarías. Total, 110 puntos.

Si exploras hoy, esperas ganar 50. Mañana conservarás el 55 si el sorteo sale mal y podrás repetir el nuevo resultado si sale mejor. Como tendrás al menos 55, seguro que mañana repetirás.

En el 55 % de los sorteos conservarás el 55. En el 45 % restante sacarás algo entre 55 y 100, con media 77,5. Ponderando cada caso por su probabilidad, mañana esperas ganar

$$
0{,}55\times55+0{,}45\times77{,}5=65{,}125.
$$

Explorar suma 115,125 puntos esperados en dos noches. **Perder 5 puntos hoy para ganar 10,125 mañana sale a cuenta.**

Sustituye el 55 por cualquier puntuación $b$ entre 50 y 100. La misma cuenta da para las dos noches

$$
50+\frac{b}{100}b+
\frac{100-b}{100}\frac{100+b}{2}
=100+\frac{b^2}{200}.
$$

Al igualar el resultado a $2b$ obtenemos $(200-b)^2=20000$. El empate ocurre en $b=200-\sqrt{20000}\approx58{,}6$. Por debajo de 50 también conviene explorar. Ganas en promedio esta noche y mañana aún podrás hacer todo lo que habrías hecho si hubieras repetido.

## Resolver diez noches empezando por el final

Acabamos de usar la solución de una noche para resolver dos. Podemos guardar esa respuesta, usarla para resolver tres y continuar hasta diez. Decidir cuándo dejar de explorar es un problema de **parada óptima**. Esta forma de resolverlo se llama **programación dinámica**.

¿Qué necesitas recordar de la partida? Bastan las noches restantes $n$, incluida la de hoy, y tu récord $b$. Los puntos acumulados ya son tuyos. Los perfiles anteriores no cambian el próximo sorteo y, para repetir, basta conocer el mejor. Estas dos cantidades describen el **estado** del juego.

Llamemos $V_n(b)$ a la máxima suma de puntos que puedes esperar **de aquí en adelante** si decides lo mejor posible. Cuando se acaban las noches, $V_0(b)=0$.

Repetir te paga $b$ y deja el mismo récord para mañana. Explorar te paga $X$ y actualiza el récord al mayor entre $b$ y $X$. En ambos casos gastas una noche. Suma lo de hoy y lo que esperas conseguir después, y elige la mayor de las dos cantidades. Acabas de construir una **ecuación de Bellman**.

$$
V_n(b)=\max\left\{
\begin{aligned}
&b+V_{n-1}(b),\\
&\mathbb{E}_X\left[X+V_{n-1}(\max(b,X))\right]
\end{aligned}
\right\}.
$$

Cada máximo tiene su función. El interior guarda el récord después de ver el resultado. El exterior elige qué hacer **antes** de verlo. Por eso hay que promediar la segunda línea sobre todos los posibles valores de $X$. Elegir después de conocer la puntuación sería una prestación bastante ambiciosa para Tinder Premium.

## La estrategia de Feynman en una servilleta

Dividamos las puntuaciones por 100. Ahora $b=0{,}7$ significa 70 puntos y $X$ se distribuye uniformemente entre 0 y 1.

Considera dos planes. Repetir hasta el final proporciona $nb$. Explorar una vez y luego repetir el mejor resultado da, en promedio, $1/2$ hoy y el nuevo récord cada una de las $n-1$ noches siguientes.

Calculemos ese récord medio. Si sale $x<b$, guardamos $b$. Si sale $x>b$, guardamos $x$. Para sumar todos los resultados posibles, cada pequeño intervalo de anchura $dx$ aporta su valor multiplicado por su probabilidad, que aquí es $dx$. Es la versión continua de la cuenta del 55.

$$
\begin{aligned}
\mathbb E[\max(b,X)]
&=\int_0^b b\,dx+\int_b^1 x\,dx\\
&=b^2+\frac{1-b^2}{2}
=\frac{1+b^2}{2}.
\end{aligned}
$$

Los planes empatan cuando

$$
nb=\frac12+(n-1)\frac{1+b^2}{2}.
$$

Multiplica por dos y agrupa los términos que llevan $n$. Aparece un cuadrado perfecto.

$$
\begin{aligned}
2nb&=n+(n-1)b^2,\\
n(1-b)^2&=b^2,\\
\sqrt n(1-b)&=b.
\end{aligned}
$$

Podemos tomar la raíz positiva porque tanto $b$ como $1-b$ son no negativos. Despejando obtenemos el umbral

$$
\boxed{b_n^*=\frac{\sqrt n}{1+\sqrt n}}.
$$

Falta justificar un detalle considerable. ¿Quién nos asegura que explorar tres veces seguidas no cambia la frontera?

Restemos al plan de explorar una vez el de repetir siempre. La ventaja es

$$
\Delta_n(b)=\frac12-b+\frac{n-1}{2}(1-b)^2.
$$

El primer término, $1/2-b$, mide lo que ganas o pierdes hoy. El segundo tiene una interpretación preciosa. Superas el récord con probabilidad $1-b$. Cuando lo superas, mejoras en promedio la mitad del hueco disponible, $(1-b)/2$. Y puedes cobrar esa mejora $n-1$ veces.

Con cada noche que pasa, $n$ disminuye y el récord solo puede mantenerse o subir. **Ambos cambios reducen o dejan igual la ventaja de explorar.** Esto permite demostrar la regla empezando por la última noche, que ya resolvimos.

Supón que la regla funciona con una noche menos. Si hoy $\Delta_n(b)\leq0$, mañana seguirá siendo no positiva, hagas lo que hagas. Por la regla de mañana, repetirás hasta el final. Así que los dos planes comparados cubren exactamente las continuaciones óptimas y puedes repetir hoy.

Si $\Delta_n(b)>0$, una sola exploración ya mejora el plan de repetir siempre. ¿Y repetir hoy para explorar mañana? Puedes adelantar esa primera exploración a hoy y trasladar la repetición al hueco que deja. Obtienes el mismo sorteo y, para cuando repitas, podrás usar un récord igual o mejor. Por tanto, conviene explorar ya y volver a calcular. Esto completa el argumento para cualquier número de noches.

| Noches restantes | Umbral óptimo |
|---:|---:|
| 100 | 90,9 % |
| 20 | 81,7 % |
| 9 | 75,0 % |
| 5 | 69,1 % |
| 4 | 66,7 % |
| 2 | 58,6 % |
| 1 | 50,0 % |

Recupera el 70 de la primera cita. Con nueve noches, la ventaja de probar una vez más es $-0{,}20+8(0{,}30)^2/2=0{,}16$, es decir, **16 puntos acumulados**. Con cuatro noches, sale $-0{,}20+3(0{,}30)^2/2=-0{,}065$. Perderías 6,5 puntos en promedio. El 70 sigue siendo el mismo. Lo que se ha encogido es el tiempo para rentabilizar el descubrimiento.

## Cuando la suerte tiene otra distribución

La cuenta anterior funciona sin suponer que todas las puntuaciones sean igual de frecuentes. Para sorteos independientes de una misma distribución conocida, con media finita y opciones recuperables de valor fijo, la frontera satisface

$$
nb=\mathbb E[X]+(n-1)\mathbb E[\max(b,X)].
$$

Basta calcular ambos promedios con las probabilidades adecuadas. Incluso manteniendo la media en 58, una herramienta que siempre rinde 58 jamás mejorará tu 70. La mezcla de 50 y 90 sí puede hacerlo. Poder descartar los malos resultados futuros y conservar los extraordinarios da valor a esa dispersión.

Si desconoces las probabilidades, una prueba también te enseña algo sobre las herramientas pendientes. Y si el rendimiento fluctúa, quizá necesites probar la misma varias veces. En el problema clásico del **bandido multibrazo**, cada palanca de una máquina ofrece premios aleatorios y debes aprender cuáles pagan mejor mientras juegas. El **aprendizaje por refuerzo** amplía la pregunta a situaciones donde tus acciones también pueden cambiar el entorno y las oportunidades futuras.

## ¿Hacemos estas cuentas los humanos?

Christian, Russek y Griffiths analizaron a 2 520 participantes en un experimento prerregistrado. Cada persona vio 84 ejemplos de puntuaciones y jugó una sola estancia de 7, 14 o 28 noches. Había cuatro distribuciones posibles, uniforme, triangular, exponencial y de ley de potencias. Para observar suficientes decisiones difíciles al final, los investigadores limitaron en algunas condiciones las puntuaciones disponibles durante parte de la estancia sin avisar a los jugadores.

El comportamiento colectivo encajaba bien con un umbral que bajaba en línea recta al reducirse la **fracción** de noches pendientes. La pendiente era común y la altura de la recta dependía de la distribución y de la duración total. Las primeras noches mostraban además una inclinación extra a explorar.

¿Cuánto costaba sustituir la curva por una recta? Según la [figura 4 del estudio](https://pmc.ncbi.nlm.nih.gov/articles/PMC13250586/), al aplicar sin errores aleatorios la regla lineal ajustada a los participantes, su puntuación esperada quedaba cerca del óptimo. Esa comparación evalúa la regla estimada. Una persona concreta podía apartarse de ella.

Una regla práctica que ahorra cálculos se llama **heurística**. Si pensar también consume tiempo y esfuerzo, interesa saber cuántos puntos adicionales compra cada cálculo. Esa es una pregunta de **racionalidad limitada**.

## Lo que se queda fuera de la servilleta

En un laboratorio puedes gastar las horas de telescopio que quedan en rastrear nuevas fuentes o en obtener un espectro más preciso de una candidata. Si buscas reducir la incertidumbre de una medida, cada observación cambia el valor de la siguiente. En una plataforma de música, recomendar un género nuevo durante un trayecto permite aprender gustos, pero repetir la canción favorita por duodécima vez puede modificar esos gustos de forma bastante drástica.

Al buscar empleo, otra entrevista consume tiempo antes de que venza una oferta. El salario, la estabilidad y la libertad de investigación difícilmente caben en una cifra. Las ofertas pueden depender del mismo presupuesto, el plazo puede cambiar y rechazar una plaza puede ser irreversible. En cada caso conviene revisar qué se gana, qué se aprende y qué opciones seguirán abiertas mañana.

Y en una cita real hay dos personas tomando decisiones. Hay reciprocidad, consentimiento, preferencias que cambian y cosas que solo se descubren al volver a quedar. Hasta la distinción entre explorar y repetir se viene abajo.

Vuelve ahora a la partida. Con tu 70 y una sola noche aún tienes un 30 % de posibilidades de batir el récord. Exactamente las mismas que cuando te quedaban nueve. Lo que ha caído a cero es el número de veces que podrás aprovechar después lo aprendido.

**La probabilidad de descubrir algo mejor puede permanecer intacta mientras el valor futuro de descubrirlo desaparece.**

---

**Para seguir leyendo** · Brian Christian, Evan M. Russek y Thomas L. Griffiths (2026). [Resolving Feynman’s restaurant problem reveals optimal solutions and human strategies](https://doi.org/10.1073/pnas.2509612123). *PNAS*, 123, e2509612123. [Texto completo](https://pmc.ncbi.nlm.nih.gov/articles/PMC13250586/) · Michael A. Gottlieb, [Feynman’s Restaurant Problem Revealed](https://www.feynmanlectures.caltech.edu/info/other/Feynmans_Restaurant_Problem_Revealed.html), Caltech, con facsímil y transcripción parcial.
