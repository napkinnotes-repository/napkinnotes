---
title: "Franjas fantasma: los patrones de moiré"          # vuestro título
author: David Barba González               # mismo nombre que en la tarjeta de autor
date: 2026-12-24          # formato YYYY-MM-DD
layout: articles
slug: prueba-barba
status: hidden            # published si ya está listo
category: Física             # categoría con mayúscula inicial
tags:                     # tags con minúscula inicial
  - óptica
  - pantallas
  - fotografía
summary: "Al fotografiar una pantalla aparecen franjas de colores que nuestros ojos no ven. En esta servilleta descubrimos de dónde salen: dos rejillas, una encima de otra, y un fenómeno llamado patrón de moiré."
image: images/barba-moire/cientifica.jpeg # imagen principal del artículo  ¡¡¡¡¡¡¡¡TIENE QUE SER JPEG EL FORMATO!!!!!
certificate: false
---

[TOC]

El otro día le saqué una foto a la página web de Napkin Notes, para fardar de que había acertado a la primera la [Científica de la Semana](https://napkinnotes.es/cientifica_de_la_semana). Al hacerlo, me di cuenta de que en la foto se veían franjas de colores, que yo con mis ojos no veía en la pantalla.  ¿Podría haber hecho una captura de pantalla? Sí. Pero si lo hubiese hecho no se me habría ocurrido el tema de este artículo. En esta servilleta vamos a aprender sobre los patrones de moiré.



## Pantallas y cámaras
El mercado actual de monitores está dominado por las pantallas LCD (_liquid crystal display_) <a class="nn-cite" href="#trendforce">[1]</a>. A diferencia de las antiguas teles de culo gordo, basadas en rayos catódicos, un LCD no genera la imagen emitiendo luz, sino filtrándola. Detrás de la pantalla, una fuente de luz (hoy en día, LEDs) ilumina de forma continua. Esa luz atraviesa primero un polarizador, que solo deja pasar la luz que oscila en una dirección concreta. Después cruza una capa de cristal líquido, cuyas moléculas se reorientan al aplicarles un voltaje y, con ello, giran más o menos la polarización de la luz. Al final espera un segundo polarizador, que solo deja salir la luz con la polarización adecuada. Así, ajustando el voltaje en cada punto de la pantalla, se decide cuánta luz sale por él. Esos puntos son los píxeles: pequeñas celdas idénticas, separadas por un fino marco opaco y ordenadas en una cuadrícula perfectamente regular.

En cambio, una cámara es una pantalla invertida. En vez de emitir luz desde cada píxel, 
el objetivo proyecta la imagen de la escena sobre el sensor, y la digitaliza contando cuántos fotones le llegan. Y, como en la pantalla, esos píxeles son celdas idénticas ordenadas en una cuadrícula regular. Al fotografiar una pantalla tenemos, por tanto, dos rejillas una encima de la otra. 

## Patrones de moiré
Al hacer una foto con nuestro teléfono a una pantalla LCD, lo que en realidad estamos haciendo es superponer dos rejillas de píxeles. Y es justo esta superposición la que produce los patrones extraños que vemos en la fotografía. El periodo de cada rejilla, el ángulo entre las líneas que atraviesan los píxeles y la perspectiva de la imagen que tomamos son los factores que determinan la forma y frecuencia de los patrones.

Estamos observando los llamados patrones de moiré, que toman su nombre de la palabra en francés que designa a un tipo de tejido que posee la propiedad de mostrar estos mismos patrones visuales repetitivos. Nacen al superponer dos rejillas de hilo de seda ligeramente giradas entre sí. Estos patrones no aparecen solamente en tejidos o en fotos, los podemos ver en muchísimos objetos de nuestra vida cotidiana, como los de la figura 2.

<figure class="nn-article-figure">
  <div style="display: flex; gap: 8px; align-items: flex-start;">
    <img src="{static}/images/barba-moire/vestido-moire.jpeg" style="flex: 0.7475 1 0; min-width: 0; width: 100%; height: auto;" alt="Vestido negro de seda moiré, con cuello y puños de encaje blanco, sobre un maniquí.">
    <img src="{static}/images/barba-moire/parada-autobus-moire.jpeg" style="flex: 0.7869 1 0; min-width: 0; width: 100%; height: auto;" alt="Marquesina de autobús con paneles de chapa perforada que, al superponerse, forman franjas.">
    <img src="{static}/images/barba-moire/jaula-zoo-moire.jpeg" style="flex: 1.4995 1 0; min-width: 0; width: 100%; height: auto;" alt="Mono ardilla en una jaula cuya doble malla metálica forma franjas onduladas.">
  </div>
  <figcaption>
    Figura 2. Patrones de moiré en la vida cotidiana. Izquierda: vestido de luto de seda moiré, Estados Unidos, década de 1860; las aguas de la tela dan nombre al fenómeno. Centro: dos paneles de chapa perforada superpuestos en una parada de autobús. Derecha: la doble malla de una jaula del zoo de San Francisco.
  </figcaption>
</figure>

## Las matemáticas de moiré: ecuación indicial
Recopilemos lo aprendido antes de pasar al modelo matemático más sencillo de los patrones. Sabemos que tenemos una fuente de luz continua, y que estamos poniendo entre la luz y el detector (nuestros ojos) dos rejillas superpuestas, giradas entre sí, que taponan la luz. Ahora vamos a ver matemáticamente por qué se forman estos patrones de una manera sencilla, a través de la conocida como ecuación indicial <a class="nn-cite" href="#saveljev">[2]</a>.

Asumamos, para simplificar el problema, que en vez de tener una cuadrícula de píxeles, tenemos dos familias de rectas paralelas, superpuestas en un plano formando un ángulo $\alpha$ entre ellas (ver figura <a href="#fig-geometria">3</a>). La familia de rectas horizontales tiene un periodo espacial $T_1$ y la de rectas oblicuas un periodo espacial $T_2$. Imaginamos pues que detrás de esta rejilla de líneas rectas hay una fuente de luz, y que dichas rectas la bloquean. ¿Cuál es la razón por la que se van a formar franjas de moiré en este sencillo sistema? En los puntos de corte de las rectas, el bloqueo de la luz es ineficiente, porque ambas rectas que se cortan están bloqueando el mismo punto. En promedio, por tanto, hay más intensidad lumínica en las zonas donde se cortan las líneas que forman las rejillas que en las zonas donde estas no se solapan y cada una tapa su propio trozo.


<figure class="nn-article-figure" id="fig-geometria">
    <img src="{static}/images/barba-moire/geometria-moire-pedro.jpeg" alt="Dos familias de rectas paralelas superpuestas, una horizontal y otra girada un ángulo alfa, y las líneas de moiré que forman.">
  <figcaption>
    Figura 3. Geometría del moiré: dos familias de rectas paralelas, de periodos $T_1$ y $T_2$, que forman un ángulo $\alpha$, generan líneas de moiré de periodo $T_m$.
  </figcaption>
</figure>

¿Cómo percibe esto el ojo? Nosotros no somos capaces de distinguir cada línea (no podemos distinguir píxeles individuales en una pantalla), así que lo que hacemos es promediar la luz que llega de pequeñas zonas, cuyo tamaño $R$ es mucho mayor que los periodos espaciales de la rejilla, $T_1, \ T_2$. Así, y centrándonos en el ejemplo de la figura <a href="#fig-geometria">3</a>, esperamos ver franjas de claridad a lo largo de las rectas con línea discontinua. Pero solo vamos a poder ver estas franjas si su periodo espacial $T_m$ es mucho más grande que el de las rejillas, de forma que no se pierda al promediar. Fijaos en que, en la figura <a href="#fig-geometria">3</a>, los puntos de corte también se alinean en la dirección perpendicular a las líneas discontinuas. Sin embargo, en esa dirección están tan juntos, a una distancia incluso menor que $T_1$ y $T_2$, que el ojo los promedia igual que hace con las propias rectas, y esas franjas no llegan a verse. 

Calculemos $T_m$ en función de $T_1, \ T_2, \alpha$. Para ello, vamos a escribir las ecuaciones para ambas familias de rectas,
$$
\begin{aligned}
y = m T_1 \\
-x \sin \alpha + y \cos \alpha &= n T_2,
\end{aligned}
$$
donde $n$ y $m$ son enteros. Hemos escrito estas rectas en su forma normal, igualando a la distancia de cada recta al origen el producto escalar entre el vector de posición $\vec{r}=(x,y)$ de un punto perteneciente a una de las rectas, con los vectores normales unitarios de ambas familias, $\vec{d}_1=(0,1)$ y $\vec{d}_2=(-\sin \alpha, \cos \alpha)$ respectivamente.

El siguiente paso es darnos cuenta de cómo varían $m$ y $n$ al movernos a lo largo de las diagonales de los rombos en la figura <a href="#fig-geometria">3</a>, es decir a lo largo de las líneas discontinuas. Al saltar de un punto de corte al siguiente, hacia arriba, $m$ y $n$ crecen una unidad, de tal forma que
$$
m-n=q
$$
es constante, con $q$ también entero. Esta es la ecuación indicial. El valor de $q$ no es más que un índice que etiqueta las líneas de moiré, que siguen a las franjas que nuestro ojo detectará como zonas luminosas. Podemos obtener la ecuación de estas rectas de moiré combinando esta última expresión con las ecuaciones de las familias de rectas que forman la rejilla. Así,
$$
xT_1 \sin \alpha + y \left(T_2 -T_1 \cos \alpha\right)=T_1 T_2 q,
$$
que es una familia de rectas con vector normal unitario 
$$
\vec{d}_{\rm moiré}=\frac{\left(T_1 \sin \alpha, T_2-T_1 \cos \alpha\right)}{\sqrt{T_1^2+T_2^2-2T_1 T_2\cos \alpha}},
$$
por lo que la distancia entre las rectas moiré y, por tanto, el periodo espacial de las mismas, es 
$$
T_m = \frac{T_1 T_2}{\sqrt{T_1^2 + T_2^2 - 2 T_1 T_2 \cos\alpha}}.
$$
A su vez, el ángulo de orientación $\theta$ con la horizontal de las rectas de moiré viene dado por
$$
\tan \theta=\frac{-T_1 \sin \alpha}{T_2 - T_1 \cos \alpha}.
$$
Para el caso simplificado en el que las rejillas tienen el mismo periodo, obtenemos expresiones sencillas para las rectas de moiré:
$$
\tan \theta =- \cot \frac{\alpha}{2}, \ T_m=\frac{T}{2\sin \frac{\alpha}{2}}.
$$


<div id="nn-moire-lab">
<style>
  #nn-moire-lab { font-family: Arial, sans-serif; display: flex; justify-content: center; margin: 28px 0; }
  #nn-moire-lab .card { width: 100%; max-width: 640px; border: 1px solid #ccc; border-radius: 8px; background: #fff; padding: 16px 18px 18px; box-shadow: 0 2px 6px rgba(0,0,0,0.08); }
  #nn-moire-lab h3 { margin: 0 0 10px; font-size: 20px; }
  #nn-moire-lab .lab { display: flex; flex-wrap: wrap; gap: 18px; align-items: flex-start; }
  #nn-moire-lab .stage { position: relative; flex: 1 1 300px; max-width: 340px; aspect-ratio: 1; background: #fff; border: 1px solid #ddd; border-radius: 4px; overflow: hidden; }
  #nn-moire-lab .stage canvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
  #nn-moire-lab .ctl { flex: 1 1 220px; display: grid; gap: 10px; font-size: 14px; }
  #nn-moire-lab .row label { display: flex; justify-content: space-between; font-weight: 600; }
  #nn-moire-lab .row output { font-weight: 400; color: #555; font-variant-numeric: tabular-nums; }
  #nn-moire-lab input[type=range] { width: 100%; accent-color: var(--richcarmine, #960018); }
  #nn-moire-lab .chk { display: flex; align-items: center; gap: 8px; cursor: pointer; }
  #nn-moire-lab .chk input { width: 18px; height: 18px; accent-color: var(--richcarmine, #960018); }
  #nn-moire-lab .read { background: #f4f4f4; border-radius: 6px; padding: 10px 12px; }
  #nn-moire-lab .read b { display: block; font-size: 20px; color: var(--richcarmine, #960018); }
  #nn-moire-lab .note { font-size: 13px; color: #555; margin: 0; }
</style>
<div class="card">
  <h3>Dos rejillas</h3>
  <div class="lab">
    <div class="stage"><canvas id="nnml-c"></canvas></div>
    <div class="ctl">
      <div class="row"><label for="nnml-T1">Periodo T₁ <output id="nnml-oT1"></output></label><input id="nnml-T1" type="range" min="4" max="30" step="0.1" value="10"></div>
      <div class="row"><label for="nnml-T2">Periodo T₂ <output id="nnml-oT2"></output></label><input id="nnml-T2" type="range" min="4" max="30" step="0.1" value="10.5"></div>
      <div class="row"><label for="nnml-al">Ángulo α <output id="nnml-oal"></output></label><input id="nnml-al" type="range" min="-30" max="30" step="0.1" value="4"></div>
      <div class="row"><label for="nnml-w">Grosor de las rectas <output id="nnml-ow"></output></label><input id="nnml-w" type="range" min="1" max="4" step="0.1" value="2"></div>
      <label class="chk"><input type="checkbox" id="nnml-blur"> Ver como el ojo (promediar)</label>
      <label class="chk"><input type="checkbox" id="nnml-idx"> Marcar las franjas</label>
      <div class="read">Periodo de las franjas, T<sub>m</sub><b id="nnml-r"></b><span id="nnml-ra"></span></div>
      <p class="note">Periodos medidos en píxeles de tu pantalla. Al promediar, el contraste está aumentado para que se vean bien las franjas.</p>
    </div>
  </div>
</div>
<script>
(function () {
  var FS = 'precision highp float;' +
    'uniform vec2 R;uniform float T1,T2,A,W,BL;uniform int IX;' +
    'float f1(vec2 p){return p.y/T1;}' +
    'float f2(vec2 p){return (-p.x*sin(A)+p.y*cos(A))/T2;}' +
    'float ln(float f,float T){float d=abs(fract(f+0.5)-0.5)*T;return smoothstep(0.5*W-0.35,0.5*W+0.35,d);}' +
    'float cb(vec2 p){return ln(f1(p),T1)*ln(f2(p),T2);}' +
    'float sl(float d){float a1=W/T1,a2=W/T2,s=0.0,mx=0.0,mn=0.0;' +
    'for(int k=1;k<=24;k++){float fk=float(k);float c=2.0*sin(3.14159265*fk*a1)/(3.14159265*fk)*2.0*sin(3.14159265*fk*a2)/(3.14159265*fk)*0.5;' +
    's+=c*cos(6.2831853*fk*d);mx+=c;mn+=c*(mod(fk,2.0)<0.5?1.0:-1.0);}' +
    'return 0.3+0.7*clamp((s-mn)/max(mx-mn,1e-6),0.0,1.0);}' +
    'void main(){vec2 p=gl_FragCoord.xy-0.5*R;float v=0.0;' +
    'if(BL<0.5){for(int i=0;i<3;i++)for(int j=0;j<3;j++)v+=cb(p+(vec2(i,j)-1.0)/3.0);v/=9.0;}' +
    'else{v=sl(f2(p)-f1(p));}' +
    'vec3 c=vec3(v);' +
    'if(IX==1){float d=f2(p)-f1(p);float gx=f2(p+vec2(1,0))-f1(p+vec2(1,0))-d,gy=f2(p+vec2(0,1))-f1(p+vec2(0,1))-d;' +
    'float q=abs(fract(d+0.5)-0.5)/max(length(vec2(gx,gy)),1e-5);c=mix(c,vec3(0.59,0.0,0.09),1.0-smoothstep(0.8,2.2,q));}' +
    'gl_FragColor=vec4(c,1.0);}';
  var VS = 'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}';
  function el(id) { return document.getElementById(id); }
  var cv = el('nnml-c');
  var g = cv.getContext('webgl', { antialias: false, preserveDrawingBuffer: true });
  var U = {};
  if (g) {
    var sh = function (t, s) { var o = g.createShader(t); g.shaderSource(o, s); g.compileShader(o); return o; };
    var pg = g.createProgram();
    g.attachShader(pg, sh(g.VERTEX_SHADER, VS)); g.attachShader(pg, sh(g.FRAGMENT_SHADER, FS));
    g.linkProgram(pg); g.useProgram(pg);
    var b = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, b);
    g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW);
    var l = g.getAttribLocation(pg, 'a'); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, 2, g.FLOAT, false, 0, 0);
    ['R', 'T1', 'T2', 'A', 'W', 'BL', 'IX'].forEach(function (n) { U[n] = g.getUniformLocation(pg, n); });
  } else {
    cv.parentNode.insertAdjacentHTML('beforeend', '<p style="position:absolute;inset:auto 12px 12px;">Tu navegador no tiene WebGL activado.</p>');
  }
  function render() {
    var T1 = +el('nnml-T1').value, T2 = +el('nnml-T2').value, al = +el('nnml-al').value, Wd = +el('nnml-w').value;
    el('nnml-ow').textContent = Wd.toFixed(1) + ' px';
    el('nnml-oT1').textContent = T1.toFixed(1) + ' px';
    el('nnml-oT2').textContent = T2.toFixed(1) + ' px';
    el('nnml-oal').textContent = al.toFixed(1) + '°';
    var a = al * Math.PI / 180, blur = el('nnml-blur').checked, idx = el('nnml-idx').checked;
    if (g) {
      var d = window.devicePixelRatio || 1, r = cv.getBoundingClientRect();
      var w = Math.max(1, Math.round(r.width * d)), h = Math.max(1, Math.round(r.height * d));
      if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
      g.viewport(0, 0, w, h);
      g.uniform2f(U.R, w, h); g.uniform1f(U.T1, T1 * d); g.uniform1f(U.T2, T2 * d); g.uniform1f(U.A, a);
      g.uniform1f(U.W, Wd * d); g.uniform1f(U.BL, blur ? 1 : 0); g.uniform1i(U.IX, idx ? 1 : 0);
      g.drawArrays(g.TRIANGLES, 0, 3);
    }
    var kx = -Math.sin(a) / T2, ky = Math.cos(a) / T2 - 1 / T1, km = Math.hypot(kx, ky);
    if (km < 1e-6) { el('nnml-r').textContent = '∞'; el('nnml-ra').textContent = 'Rejillas idénticas y alineadas: no hay franjas.'; return; }
    var ang = Math.atan2(-kx, ky) * 180 / Math.PI;
    el('nnml-r').textContent = (1 / km).toFixed(1) + ' px';
    el('nnml-ra').textContent = 'Franjas inclinadas ' + ((((ang + 90) % 180) + 180) % 180 - 90).toFixed(1) + '° respecto a la horizontal.';
  }
  var pend = 0;
  function sched() { if (!pend) pend = requestAnimationFrame(function () { pend = 0; render(); }); }
  ['nnml-T1', 'nnml-T2', 'nnml-al', 'nnml-w', 'nnml-blur', 'nnml-idx'].forEach(function (id) { el(id).addEventListener('input', sched); });
  if (window.ResizeObserver) new ResizeObserver(sched).observe(cv);
  render();
})();
</script>
</div>

Hagamos una prueba sencilla. La aplicación justo arriba dibuja las dos rejillas y nos permite controlar sus periodos espaciales, su ángulo de giro y el grosor de las líneas (recordad que cuanto más gruesas, menos luz dejan pasar). Si después de elegir la estructura entornáis los ojos (equivalente a marcar el tick de "Ver como el ojo" en la aplicación), podéis ver los patrones de moiré. Y si encendéis el tick de "Marcar las franjas", aparecerán superpuestas las rectas de moiré calculadas con las expresiones que acabamos de obtener, y podéis comprobar cómo se ajustan perfectamente al efecto visual observado. El periodo $T_m$ y la inclinación de las franjas que muestra la aplicación salen también de esas mismas expresiones.

## De nuevo, pantallas y cámaras
Habiendo ahora entendido cómo funcionan geométricamente los patrones de moiré, volvamos a las pantallas y cámaras. En el ejemplo de la portada, la pantalla y la cámara hacen las veces de nuestras rejillas en el modelo matemático sencillo que hemos desarrollado. Pero no son rectas, son cuadrículas, así que en cada rejilla tenemos dos familias de rectas. Esta es la primera complicación, que hará aparecer patrones de orden superior. 

Pero hay otra complicación, más interesante, que es el color. Cada píxel de nuestra pantalla en realidad son tres subpíxeles –rojo, verde y azul– que no comparten la misma coordenada: están desplazados entre ellos. Cada color por tanto va a formar su propia rejilla, y por eso en nuestra imagen de la portada aparecen franjas de los tres colores en distintos lugares.

Y los patrones son extremadamente sensibles a la perspectiva, porque al girar el móvil o la cámara, o al tener una pantalla curva, los periodos espaciales y ángulos de giro cambian muy rápidamente, y con ellos las franjas. 

Por último: ¿por qué no vemos ningún patrón con nuestros ojos al mirar una pantalla? Los conos que en nuestra retina recogen luz cuando fijamos nuestra mirada en un objeto están ordenados en un mosaico casi hexagonal <a class="nn-cite" href="#curcio">[3]</a>. Si la luz simplemente viajase de la pantalla a los conos, probablemente veríamos patrones de moiré en las pantallas continuamente. Lo que lo evita es que las lentes que la luz debe atravesar antes de llegar a ellos (el cristalino y la córnea) emborronan la cuadrícula de píxeles de la pantalla, de forma que a los conos no llega una segunda rejilla nítida con la que formar el moiré. Un filtro antimoiré perfecto.

## Referencias

<ol class="nn-references">

  <li id="trendforce">
    TrendForce (2026). OLED Monitors Storm the Premium Segment—The Race Is On. <em>TrendForce Insights</em>, 3 de junio de 2026.
    <a href="https://www.trendforce.com/insights/oled-monitor" target="_blank" rel="noopener noreferrer">https://www.trendforce.com/insights/oled-monitor</a>
  </li>

  <li id="saveljev">
    V. Saveljev, S.-K. Kim y J. Kim (2018). Moiré effect in displays: a tutorial. <em>Optical Engineering</em>, 57, 3, 030803.
    <a href="https://doi.org/10.1117/1.OE.57.3.030803" target="_blank" rel="noopener noreferrer">https://doi.org/10.1117/1.OE.57.3.030803</a>
  </li>
  <li id="curcio">
    C. A. Curcio y K. R. Sloan (1992). Packing geometry of human cone photoreceptors: variation with eccentricity and evidence for local anisotropy. <em>Visual Neuroscience</em>, 9, 2, 169–180.
    <a href="https://doi.org/10.1017/S0952523800009639" target="_blank" rel="noopener noreferrer">https://doi.org/10.1017/S0952523800009639</a>
  </li>

</ol>



Créditos de la Figura 2: vestido de luto, The Metropolitan Museum of Art (dominio público); parada de autobús, Ildar Sagdejev, Wikimedia Commons (<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.es" target="_blank" rel="noopener noreferrer">CC BY-SA 4.0</a>); jaula del zoo de San Francisco, Brocken Inaglory, Wikimedia Commons (<a href="https://creativecommons.org/licenses/by-sa/3.0/deed.es" target="_blank" rel="noopener noreferrer">CC BY-SA 3.0</a>).
