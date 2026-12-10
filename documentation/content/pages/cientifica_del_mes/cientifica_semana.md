Title: Científica de la semana
Slug: cientifica_de_la_semana
Status: published
Summary: Adivina cada semana qué científica se esconde detrás de las casillas. Tienes cinco intentos.
Image: pages/cientifica_del_mes/imagenes/servilleta_cientifica.jpeg

<script src="/code/cientifica-del-mes/cientifica-data.js"></script>

<style>
.nn-comments {
  display: none !important;
}
.nn-scientist-game {
  --nn-red: #b81424;
  --nn-text: #1f2937;
  --nn-muted: #64748b;
  --nn-border: #d7dce2;
  --nn-correct: #6aaa64;
  --nn-present: #c9b458;
  --nn-absent: #787c7e;
  --nn-soft: #f7f7f5;
  width: 100%;
  max-width: 780px;
  margin: 10px auto 40px;
  color: var(--nn-text);
  box-sizing: border-box;
}

.nn-scientist-game * {
  box-sizing: border-box;
}

.page-header h1 a {
  display: inline-flex;
  align-items: center;
  gap: 12px;
}

.page-header h1 a::before {
  content: "";
  flex: 0 0 64px;
  width: 64px;
  height: 64px;
  background: url("/pages/cientifica_del_mes/imagenes/logo_cientifica_semana.png") center / contain no-repeat;
}

.nn-scientist-intro {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 9px;
  max-width: 640px;
  margin: 0 auto 10px;
  padding: 0 8px;
}

.nn-scientist-intro-text {
  margin: 0;
  color: var(--nn-text);
  font-size: clamp(.95rem, 2.4vw, 1.12rem);
  font-weight: 700;
  line-height: 1.3;
  text-align: center;
}

.nn-scientist-help-button {
  display: inline-flex;
  flex: 0 0 30px;
  align-items: center;
  justify-content: center;
  width: 30px;
  height: 30px;
  padding: 0;
  border: 2px solid var(--nn-red);
  border-radius: 50%;
  background: #fff;
  color: var(--nn-red);
  font: inherit;
  font-size: 1rem;
  font-weight: 800;
  line-height: 1;
  cursor: pointer;
}

.nn-scientist-help-button:hover {
  background: rgba(184, 20, 36, .05);
}

.nn-scientist-help-modal {
  position: fixed;
  z-index: 10000;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  background: rgba(15, 23, 42, .62);
}

.nn-scientist-help-modal[hidden] {
  display: none;
}

.nn-scientist-help-dialog {
  position: relative;
  width: min(720px, 100%);
  max-height: calc(100vh - 40px);
  overflow-y: auto;
  padding: 24px 26px;
  border-radius: 14px;
  background: #fff;
  box-shadow: 0 18px 55px rgba(15, 23, 42, .3);
}

.nn-scientist-help-title {
  margin: 0 42px 16px 0;
  color: var(--nn-red);
  font-size: 1.25rem;
}

.nn-scientist-help-close {
  position: absolute;
  top: 13px;
  right: 14px;
  width: 34px;
  height: 34px;
  padding: 0;
  border: 0;
  border-radius: 50%;
  background: var(--nn-soft);
  color: var(--nn-text);
  font: inherit;
  font-size: 1.55rem;
  line-height: 1;
  cursor: pointer;
}

.nn-scientist-help-dialog p {
  margin: 0 0 13px;
  hyphens: auto;
  line-height: 1.55;
  text-align: justify;
}

.nn-scientist-help-dialog a {
  color: var(--nn-red);
  font-weight: 700;
}

.nn-scientist-help-legend {
  display: grid;
  gap: 8px;
  margin: 16px 0;
}

.nn-scientist-help-legend-row {
  display: flex;
  align-items: flex-start;
  gap: 9px;
  line-height: 1.45;
}

.nn-scientist-help-legend-row .nn-scientist-legend-box {
  flex: 0 0 14px;
  margin-top: 3px;
}

.nn-scientist-help-warning {
  margin-bottom: 0 !important;
  padding: 10px 12px;
  border-left: 3px solid var(--nn-red);
  background: #fff8f8;
}

.nn-scientist-summary {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: 6px 12px;
  align-items: center;
  max-width: 640px;
  margin: 0 auto 8px;
  padding: 0 8px;
}

.nn-scientist-rules-main,
.nn-scientist-rules-structure {
  margin: 0;
  color: var(--nn-muted);
  line-height: 1.35;
  text-align: center;
}

.nn-scientist-rules-main {
  grid-column: 1 / -1;
  grid-row: 1;
  font-size: .9rem;
  font-weight: 700;
}

.nn-scientist-rules-structure {
  grid-column: 1 / -1;
  grid-row: 2;
  font-size: .82rem;
}

.nn-scientist-hint-box {
  display: contents;
}

.nn-scientist-hint-box[hidden] {
  display: none;
}

.nn-scientist-hint-button {
  grid-column: 2;
  grid-row: 3;
  padding: 5px 11px;
  border: 1px solid var(--nn-red);
  border-radius: 999px;
  background: #fff;
  color: var(--nn-red);
  font: inherit;
  font-size: .82rem;
  font-weight: 700;
  cursor: pointer;
}

.nn-scientist-hint-button:hover {
  background: rgba(184, 20, 36, .05);
}

.nn-scientist-hint-button:disabled {
  cursor: default;
  opacity: .55;
}

.nn-scientist-hint-text {
  grid-column: 1 / -1;
  grid-row: 4;
  margin: 2px 0 0;
  padding: 8px 10px;
  border-left: 2px solid var(--nn-red);
  background: #fff8f8;
  color: var(--nn-text);
  font-size: .82rem;
  font-style: italic;
  line-height: 1.4;
}

.nn-scientist-hint-text[hidden] {
  display: none;
}

.nn-scientist-hint-counter {
  display: block;
  margin: 0 0 4px;
  color: var(--nn-red);
  font-style: normal;
  font-weight: 700;
}

.nn-scientist-legend {
  grid-column: 1;
  grid-row: 3;
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-start;
  gap: 5px 14px;
  margin: 2px 0 0;
  color: var(--nn-muted);
  font-size: .75rem;
}

.nn-scientist-legend-item {
  display: inline-flex;
  align-items: center;
  gap: 6px;
}

.nn-scientist-legend-box {
  width: 14px;
  height: 14px;
  border-radius: 3px;
}

.nn-scientist-legend-box.correct {
  background: var(--nn-correct);
}

.nn-scientist-legend-box.present {
  background: var(--nn-present);
}

.nn-scientist-legend-box.absent {
  background: var(--nn-absent);
}

.nn-scientist-napkin {
  position: relative;

  width: 120%;
  max-width: 912px;
  margin: 4px 0 28px;

  left: 50%;
  transform: translateX(-50%) rotate(-0.15deg);

  padding: 108px 48px 84px;

  background-image:
    url("/pages/cientifica_del_mes/imagenes/servilleta_cientifica.jpeg");
  background-repeat: no-repeat;
  background-position: center;
  background-size: 100% 100%;

  border: 0;
  box-shadow: none;
}

.nn-scientist-board {
  position: relative;
  z-index: 1;
  display: flex;
  flex-direction: column;
  gap: 10px;
  width: 100%;
  margin: 0 auto;
}

.nn-scientist-row {
  display: flex;
  flex-wrap: nowrap;
  justify-content: center;
  align-items: center;
  gap: 10px;
  width: 100%;
  min-width: 0;
}

.nn-scientist-word {
  display: grid;
  gap: 4px;
  min-width: 0;
}

.nn-scientist-space {
  width: 10px;
  flex: 0 0 10px;
  color: #a5adb8;
  font-weight: 700;
  text-align: center;
  user-select: none;
}

.nn-scientist-cell {
  position: relative;

  width: var(--cell-size, 44px);
  height: var(--cell-size, 44px);
  min-width: 0;

  border: 0;
  border-radius: 2px;

  display: flex;
  align-items: center;
  justify-content: center;

  background: transparent;

  color: #244b78;

  font-size: clamp(.58rem, calc(var(--cell-size) * .48), 1.2rem);
  line-height: 1;
  font-weight: 800;
  text-transform: uppercase;

  transition:
    transform .15s ease,
    background .2s ease,
    color .2s ease;
}


.nn-scientist-cell::before {
  content: "";
  position: absolute;
  inset: -3px;
  pointer-events: none;

  background-repeat: no-repeat;
  background-position: center;
  background-size: 100% 100%;

  opacity: .9;
}




.nn-sketch-0 {
  transform: rotate(-0.8deg);
}

.nn-sketch-0::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M6 9 C28 5 70 9 94 6 M94 6 C97 32 92 67 95 94 M95 94 C70 97 30 91 6 95 M6 95 C3 69 9 34 6 9' fill='none' stroke='%23244b78' stroke-width='3.2' stroke-linecap='round' stroke-dasharray='10 5 4 7 8 4'/%3E%3C/svg%3E");
}


.nn-sketch-1 {
  transform: rotate(0.55deg) translateY(1px);
}

.nn-sketch-1::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M8 6 C34 9 65 4 93 9 M93 9 C91 35 98 65 92 95 M92 95 C65 91 35 98 7 92 M7 92 C10 64 3 35 8 6' fill='none' stroke='%23244b78' stroke-width='2.8' stroke-linecap='round' stroke-dasharray='7 4 11 6 3 5'/%3E%3C/svg%3E");
}


.nn-sketch-2 {
  transform: rotate(-0.35deg) translateX(-1px);
}

.nn-sketch-2::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M5 11 C31 5 65 7 96 8 M96 8 C92 34 96 67 91 93 M91 93 C63 98 34 94 8 96 M8 96 C5 70 4 37 5 11' fill='none' stroke='%23244b78' stroke-width='3.5' stroke-linecap='round' stroke-dasharray='5 4 9 3 12 6'/%3E%3C/svg%3E");
}


.nn-sketch-3 {
  transform: rotate(0.9deg);
}

.nn-sketch-3::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M9 7 C35 6 64 11 92 5 M92 5 C98 29 91 64 96 92 M96 92 C68 94 37 99 5 93 M5 93 C8 65 4 31 9 7' fill='none' stroke='%23244b78' stroke-width='3' stroke-linecap='round' stroke-dasharray='12 5 5 3 7 6'/%3E%3C/svg%3E");
}


.nn-sketch-4 {
  transform: rotate(-1.05deg) translateY(-1px);
}

.nn-sketch-4::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M6 6 C31 11 71 3 95 10 M95 10 C90 39 97 66 92 96 M92 96 C63 92 31 97 5 90 M5 90 C11 66 2 34 6 6' fill='none' stroke='%23244b78' stroke-width='2.7' stroke-linecap='round' stroke-dasharray='8 3 4 6 10 5'/%3E%3C/svg%3E");
}


.nn-sketch-5 {
  transform: rotate(0.25deg) translateX(1px);
}

.nn-sketch-5::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M10 9 C32 3 68 10 91 7 M91 7 C97 31 94 71 96 91 M96 91 C72 98 31 92 7 96 M7 96 C3 69 10 35 10 9' fill='none' stroke='%23244b78' stroke-width='3.4' stroke-linecap='round' stroke-dasharray='4 5 11 4 6 3'/%3E%3C/svg%3E");
}


.nn-sketch-6 {
  transform: rotate(-0.55deg);
}

.nn-sketch-6::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M5 8 C29 10 68 4 96 7 M96 7 C91 34 97 63 93 95 M93 95 C68 91 34 98 9 92 M9 92 C4 66 7 34 5 8' fill='none' stroke='%23244b78' stroke-width='3.1' stroke-linecap='round' stroke-dasharray='9 6 3 4 13 5'/%3E%3C/svg%3E");
}


.nn-sketch-7 {
  transform: rotate(1.1deg) translateY(1px);
}

.nn-sketch-7::before {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M8 10 C33 5 62 9 94 6 M94 6 C95 36 90 63 96 94 M96 94 C65 96 39 91 5 95 M5 95 C9 66 3 36 8 10' fill='none' stroke='%23244b78' stroke-width='2.9' stroke-linecap='round' stroke-dasharray='6 3 10 7 4 4'/%3E%3C/svg%3E");
}

.nn-scientist-cell.filled {
  color: #18395f;
}

.nn-scientist-cell.correct,
.nn-scientist-cell.present,
.nn-scientist-cell.absent {
  color: #fff;
}

.nn-scientist-cell.correct {
  background: var(--nn-correct);
}

.nn-scientist-cell.present {
  background: var(--nn-present);
}

.nn-scientist-cell.absent {
  background: var(--nn-absent);
}
.nn-scientist-cell.correct::before,
.nn-scientist-cell.present::before,
.nn-scientist-cell.absent::before {
  opacity: .25;
}
.nn-scientist-cell.reveal {
  animation: nnScientistFlip .36s ease;
}

@keyframes nnScientistFlip {
  0% { transform: rotateX(0deg); }
  50% { transform: rotateX(90deg); }
  100% { transform: rotateX(0deg); }
}

.nn-scientist-form {
  max-width: 580px;
  margin: 0 auto;
}

.nn-scientist-label {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}

.nn-scientist-input-row {
  display: flex;
  gap: 8px;
}

.nn-scientist-input {
  width: 100%;
  min-width: 0;
  height: 44px;
  padding: 0 12px;
  border: 2px solid var(--nn-border);
  border-radius: 6px;
  background: #fff;
  font: inherit;
  font-size: 1rem;
  text-transform: uppercase;
}

.nn-scientist-input:focus {
  outline: none;
  border-color: var(--nn-red);
  box-shadow: 0 0 0 3px rgba(184, 20, 36, .08);
}

.nn-scientist-submit {
  width: 48px;
  min-width: 48px;
  height: 44px;
  padding: 0;
  border: 2px solid var(--nn-red);
  border-radius: 6px;
  background: var(--nn-red);
  color: #fff;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font: inherit;
  font-weight: 700;
  cursor: pointer;
}

.nn-scientist-submit-symbol {
  display: block;
  font-size: 2rem;
  line-height: 1;
  transform: translateY(-1px);
}

.nn-scientist-submit:hover {
  filter: brightness(.96);
}

.nn-scientist-submit:disabled,
.nn-scientist-input:disabled {
  cursor: not-allowed;
  opacity: .62;
}

.nn-scientist-message {
  min-height: 1.4em;
  margin: 9px 0 0;
  color: var(--nn-red);
  text-align: center;
  font-size: .9rem;
  font-weight: 600;
}

.nn-scientist-counter {
  margin: 10px 0 0;
  color: var(--nn-muted);
  text-align: center;
  font-size: .86rem;
}

.nn-scientist-result {
  max-width: 640px;
  margin: 26px auto 0;
  padding: 22px;
  border: 1px solid #e2e5e9;
  border-radius: 12px;
  background: var(--nn-soft);
}

.nn-scientist-result[hidden] {
  display: none;
}

.nn-scientist-result-heading {
  margin: 0 0 16px;
  text-align: center;
}

.nn-scientist-result-heading strong {
  color: var(--nn-red);
}

.nn-scientist-profile {
  display: grid;
  grid-template-columns: 150px 1fr;
  gap: 18px;
  align-items: start;
}

.nn-scientist-photo-block {
  width: 150px;
  text-align: center;
}

.nn-scientist-photo {
  width: 118px;
  height: 118px;
  object-fit: cover;
  border-radius: 10px;
  display: block;
  margin: 0 auto;
}

.nn-scientist-photo-credit {
  margin: 7px 0 0;
  color: var(--nn-muted);
  font-size: .68rem;
  line-height: 1.35;
}

.nn-scientist-photo-credit a {
  color: inherit;
  text-decoration: underline;
}

.nn-scientist-profile h3 {
  margin: 0 0 7px;
}

.nn-scientist-profile p {
  margin: 0 0 12px;
  line-height: 1.55;
}

.nn-scientist-more {
  display: inline-block;
  color: var(--nn-red);
  font-weight: 700;
  text-decoration: none;
}

.nn-scientist-more:hover {
  text-decoration: underline;
}

.nn-scientist-project-credits {
  max-width: 640px;
  margin: 20px auto 0;
  padding: 14px 12px 0;
  border-top: 1px solid #dfe3e8;
  color: var(--nn-muted);
  font-size: .75rem;
  line-height: 1.45;
  text-align: center;
}

.nn-scientist-project-credits-title {
  margin: 0 0 5px;
  color: var(--nn-text);
  font-weight: 700;
}

.nn-scientist-project-credits p:not(.nn-scientist-project-credits-title) {
  margin: 2px 0;
  padding-left: 18px;
  text-align: left;
}

.nn-scientist-project-credits a {
  color: var(--nn-red);
  font-weight: 700;
  text-decoration: none;
}

.nn-scientist-project-credits a:hover {
  text-decoration: underline;
}



.nn-scientist-unavailable {
  max-width: 580px;
  margin: 30px auto;
  padding: 18px;
  border: 1px solid #e2e5e9;
  border-radius: 10px;
  background: var(--nn-soft);
  text-align: center;
}

@media (max-width: 620px) {
  .page-header h1 a {
    gap: 8px;
  }

  .page-header h1 a::before {
    flex-basis: 48px;
    width: 48px;
    height: 48px;
  }

  .nn-scientist-intro {
    align-items: flex-start;
  }

  .nn-scientist-help-modal {
    padding: 38px 14px;
  }

  .nn-scientist-help-dialog {
    max-height: 70vh;
    max-height: 70dvh;
    padding: 22px 18px;
  }

  .nn-scientist-help-title {
    font-size: 1.1rem;
  }

  .nn-scientist-row {
    gap: 5px;
  }
.nn-scientist-napkin {
  width: 115%;
  max-width: none;
  padding: 67px 14px 55px;
}
  .nn-scientist-word {
    gap: 2px;
  }
.nn-scientist-game {
  overflow-x: hidden;
}
  .nn-scientist-space {
    width: 5px;
    flex-basis: 5px;
    font-size: .72rem;
  }

  .nn-scientist-summary {
    gap: 5px 8px;
    padding: 0 4px;
  }

  .nn-scientist-rules-main {
    font-size: .82rem;
  }

  .nn-scientist-rules-structure,
  .nn-scientist-hint-text {
    font-size: .76rem;
  }

  .nn-scientist-legend {
    gap: 4px 9px;
    font-size: .69rem;
  }

  .nn-scientist-profile {
    grid-template-columns: 1fr;
    text-align: center;
  }

  .nn-scientist-photo-block {
    margin: 0 auto;
  }

  .nn-scientist-photo {
    margin: 0 auto;
  }
}
</style>

<div class="nn-scientist-game" id="nnScientistGame">
  <div class="nn-scientist-intro">
    <p class="nn-scientist-intro-text">Adivina nuestra científica oculta siguiendo la misma dinámica de Wordle</p>
    <button
      class="nn-scientist-help-button"
      id="nnScientistHelpButton"
      type="button"
      aria-label="Cómo jugar"
      aria-haspopup="dialog"
      aria-controls="nnScientistHelpModal"
    >?</button>
  </div>

  <div class="nn-scientist-help-modal" id="nnScientistHelpModal" hidden>
    <div
      class="nn-scientist-help-dialog"
      role="dialog"
      aria-modal="true"
      aria-labelledby="nnScientistHelpTitle"
    >
      <button
        class="nn-scientist-help-close"
        id="nnScientistHelpClose"
        type="button"
        aria-label="Cerrar"
      >×</button>

      <h2 class="nn-scientist-help-title" id="nnScientistHelpTitle">Cómo jugar</h2>

      <p>El objetivo es sencillo: adivina el nombre de nuestra científica oculta en un máximo de 5 intentos, siguiendo la misma mecánica de juegos como <a href="https://www.nytimes.com/games/wordle/index.html" target="_blank" rel="noopener noreferrer">Wordle</a> o <a href="https://lapalabradeldia.com/" target="_blank" rel="noopener noreferrer">La palabra del día</a>.</p>

      <p>La científica aparecerá generalmente con un nombre y un apellido, escritos en su idioma original, tal y como se la conoce popularmente, sin tildes ni caracteres especiales. Por ejemplo, si tuvieras que adivinar a Emma Charlotte Duerre Watson (Hermione Granger para los amigos), tendrías que escribir Emma Watson. Para ayudarte, te proporcionamos hasta 4 pistas que podrás ir desbloqueando una a una.</p>

      <p>En cada intento, sabrás de antemano cuántas palabras componen el nombre de la científica y el número de letras que tiene cada una. Puedes probar cualquier combinación de letras, en cualquier idioma o inventada, siempre que completes todas las casillas de cada una de las palabras.</p>

      <p>Después de cada intento, el color de las casillas cambiará para indicarte cómo de cerca estás de acertar:</p>

      <div class="nn-scientist-help-legend">
        <div class="nn-scientist-help-legend-row">
          <span class="nn-scientist-legend-box correct" aria-hidden="true"></span>
          <span><strong>Verde:</strong> la letra está en esa palabra y está en la posición correcta.</span>
        </div>
        <div class="nn-scientist-help-legend-row">
          <span class="nn-scientist-legend-box present" aria-hidden="true"></span>
          <span><strong>Amarillo:</strong> la letra está en esa palabra, pero no está en la posición correcta; se encuentra en otro sitio.</span>
        </div>
        <div class="nn-scientist-help-legend-row">
          <span class="nn-scientist-legend-box absent" aria-hidden="true"></span>
          <span><strong>Gris:</strong> la letra no aparece en esa palabra.</span>
        </div>
      </div>

      <p class="nn-scientist-help-warning"><strong>Atención:</strong> nombre y apellido se comprueban por separado. Una letra amarilla en el apellido indica que esta letra está en otra posición del apellido, no del nombre. Una letra gris solo descarta esa letra en esa palabra concreta.</p>
    </div>
  </div>

  <div class="nn-scientist-summary">
    <p class="nn-scientist-rules-main" id="nnScientistRules"></p>

    <div
      class="nn-scientist-hint-box"
      id="nnScientistHintBox"
      hidden
    >
      <button
        class="nn-scientist-hint-button"
        id="nnScientistHintButton"
        type="button"
        aria-expanded="false"
        aria-controls="nnScientistHintText"
      >¿Pista?</button>

      <p
        class="nn-scientist-hint-text"
        id="nnScientistHintText"
        aria-live="polite"
        hidden>
      </p>
    </div>

    <p class="nn-scientist-rules-structure" id="nnScientistStructure"></p>

    <div class="nn-scientist-legend" aria-label="Leyenda de colores">
      <span class="nn-scientist-legend-item">
        <span class="nn-scientist-legend-box correct" aria-hidden="true"></span>
        letra y posición correctas
      </span>
      <span class="nn-scientist-legend-item">
        <span class="nn-scientist-legend-box present" aria-hidden="true"></span>
        letra en otra posición
      </span>
      <span class="nn-scientist-legend-item">
        <span class="nn-scientist-legend-box absent" aria-hidden="true"></span>
        letra ausente
      </span>
    </div>
  </div>

<div class="nn-scientist-napkin">
  <div
    class="nn-scientist-board"
    id="nnScientistBoard"
    aria-label="Tablero de cinco intentos">
  </div>
</div>
  <form class="nn-scientist-form" id="nnScientistForm" novalidate>
    <label class="nn-scientist-label" for="nnScientistGuess">Escribe tu intento</label>
    <div class="nn-scientist-input-row">
      <input
        class="nn-scientist-input"
        id="nnScientistGuess"
        name="guess"
        type="text"
        autocomplete="off"
        autocapitalize="characters"
        spellcheck="false"
        maxlength="60"
        aria-describedby="nnScientistMessage"
      >
      <button
        class="nn-scientist-submit"
        id="nnScientistSubmit"
        type="submit"
        aria-label="Probar"
        title="Probar"
      ><span class="nn-scientist-submit-symbol" aria-hidden="true">↵</span></button>
    </div>
    <p class="nn-scientist-message" id="nnScientistMessage" aria-live="polite"></p>
    <p class="nn-scientist-counter" id="nnScientistCounter">Intento 1 de 5</p>
  </form>

  <section class="nn-scientist-result" id="nnScientistResult" hidden aria-live="polite">
    <p class="nn-scientist-result-heading" id="nnScientistResultHeading"></p>
    <div class="nn-scientist-profile">
      <div class="nn-scientist-photo-block">
        <img class="nn-scientist-photo" id="nnScientistPhoto" src="" alt="">
        <p class="nn-scientist-photo-credit" id="nnScientistPhotoCredit" hidden></p>
      </div>
      <div>
        <h3 id="nnScientistName"></h3>
        <p id="nnScientistBio"></p>
        <a class="nn-scientist-more" id="nnScientistMore" href="">Conoce más →</a>
      </div>
    </div>

  </section>

  <div class="nn-scientist-project-credits">
    <p class="nn-scientist-project-credits-title">Autores</p>
    <p><a href="/autor/paz-albares-vicente">Paz Albares Vicente</a>: creadora, selección de científicas y elaboración de la base de datos.</p>
    <p><a href="/autor/david-figueruelo-hernan">David Figueruelo Hernán</a>: desarrollo técnico e implementación web.</p>
  </div>

  
</div>

<script>
(function () {
  "use strict";

  const MAX_ATTEMPTS = 5;

  const game = document.getElementById("nnScientistGame");
  const helpButton = document.getElementById("nnScientistHelpButton");
  const helpModal = document.getElementById("nnScientistHelpModal");
  const helpClose = document.getElementById("nnScientistHelpClose");
  const board = document.getElementById("nnScientistBoard");
  const form = document.getElementById("nnScientistForm");
  const input = document.getElementById("nnScientistGuess");
  const submit = document.getElementById("nnScientistSubmit");
  const message = document.getElementById("nnScientistMessage");
  const counter = document.getElementById("nnScientistCounter");
  const rules = document.getElementById("nnScientistRules");
  const structure = document.getElementById("nnScientistStructure");
  const result = document.getElementById("nnScientistResult");
  const hintBox = document.getElementById("nnScientistHintBox");
  const hintButton = document.getElementById("nnScientistHintButton");
  const hintText = document.getElementById("nnScientistHintText");
  const resultHeading = document.getElementById("nnScientistResultHeading");
  const photo = document.getElementById("nnScientistPhoto");
  const photoCredit = document.getElementById("nnScientistPhotoCredit");
  const scientistName = document.getElementById("nnScientistName");
  const bio = document.getElementById("nnScientistBio");
  const more = document.getElementById("nnScientistMore");

  let previousBodyOverflow = "";

  function openHelp() {
    previousBodyOverflow = document.body.style.overflow;
    helpModal.hidden = false;
    document.body.style.overflow = "hidden";
    helpClose.focus();
  }

  function closeHelp() {
    if (helpModal.hidden) {
      return;
    }

    helpModal.hidden = true;
    document.body.style.overflow = previousBodyOverflow;
    helpButton.focus();
  }

  helpButton.addEventListener("click", openHelp);
  helpClose.addEventListener("click", closeHelp);

  helpModal.addEventListener("click", function (event) {
    if (event.target === helpModal) {
      closeHelp();
    }
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && !helpModal.hidden) {
      closeHelp();
    }
  });


  function getMadridCalendarDate() {
    const parts = new Intl.DateTimeFormat("en-GB", {
      timeZone: "Europe/Madrid",
      year: "numeric",
      month: "2-digit",
      day: "2-digit"
    }).formatToParts(new Date());

    const values = {};

    parts.forEach(function (part) {
      if (part.type !== "literal") {
        values[part.type] = part.value;
      }
    });

    return new Date(Date.UTC(
      Number(values.year),
      Number(values.month) - 1,
      Number(values.day)
    ));
  }

  function getActiveScientistPeriod() {
    const today = getMadridCalendarDate().toISOString().slice(0, 10);
    const calendar = window.NN_SCIENTIST_WEEKS || {};

    const activationDate = Object.keys(calendar)
      .filter(function (date) {
        return date <= today;
      })
      .sort()
      .pop();

    return {
      today: today,
      activationDate: activationDate || null,
      scientistKey: activationDate ? calendar[activationDate] : null
    };
  }

  const activePeriod = getActiveScientistPeriod();
  const activationDate = activePeriod.activationDate;
  const scientistKey = activePeriod.scientistKey;

  const scientist =
    scientistKey &&
    window.NN_SCIENTISTS &&
    window.NN_SCIENTISTS[scientistKey];

  if (!scientist) {
    game.innerHTML =
      '<div class="nn-scientist-unavailable">' +
      "<strong>No hay una científica configurada para esta semana.</strong><br>" +
      "Fecha en Madrid: " + activePeriod.today +
      "</div>";
    return;
  }

  const hints = Array.isArray(scientist.pista)
    ? scientist.pista
    : typeof scientist.pista === "string"
      ? [scientist.pista]
      : [];

  const cleanHints = hints
    .map(function (hint) {
      return String(hint).trim();
    })
    .filter(function (hint) {
      return hint !== "";
    });

  if (cleanHints.length > 0) {
    let visibleHintCount = 0;

    hintBox.hidden = false;

    hintButton.addEventListener("click", function () {
      visibleHintCount += 1;
      hintText.hidden = false;
      hintText.textContent = "";

      const hintCounterLine = document.createElement("span");
      hintCounterLine.className = "nn-scientist-hint-counter";
      hintCounterLine.textContent =
        "Pistas: " + visibleHintCount + " de " + cleanHints.length;
      hintText.appendChild(hintCounterLine);

      cleanHints
        .slice(0, visibleHintCount)
        .forEach(function (hint, index) {
          const line = document.createElement("span");
          line.innerHTML = (index + 1) + ". " + hint;
          line.style.display = "block";
          hintText.appendChild(line);
        });

      hintButton.setAttribute("aria-expanded", "true");

      if (visibleHintCount >= cleanHints.length) {
        hintButton.disabled = true;
        hintButton.title = "No hay más pistas";
      }
    });
  }
  function normalizeName(value) {
    return String(value)
      .trim()
      .replace(/\s+/g, " ")
      .toUpperCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "");
  }

  const answer = normalizeName(scientist.answer);
  const answerWords = answer.split(" ");
  const wordLengths = answerWords.map(function (word) {
    return word.length;
  });

  const storageKey =
    "nn_scientist_" + activationDate + "_" + scientistKey;

  function formatStructure() {
    return wordLengths
      .map(function (length) {
        return length + (length === 1 ? " letra" : " letras");
      })
      .join(" + ");
  }

  rules.textContent =
    MAX_ATTEMPTS +
    " intentos: " +
    answerWords.length +
    (answerWords.length === 1 ? " palabra" : " palabras");

  structure.textContent = formatStructure() + " · No tildes";

  input.placeholder = wordLengths
    .map(function (length) {
      return "_".repeat(length);
    })
    .join(" ");

  function calculateCellSize() {
    const totalLetters = wordLengths.reduce(function (sum, value) {
      return sum + value;
    }, 0);

    const isMobile = (window.innerWidth || 800) <= 620;
    const boardWidth = board.clientWidth || Math.min(window.innerWidth || 800, 780);
    const spacesWidth = Math.max(0, answerWords.length - 1) * (isMobile ? 8 : 15);
    const gapsWidth = Math.max(0, totalLetters - answerWords.length) * (isMobile ? 2 : 4);
    const horizontalSafety = isMobile ? 64 : 32;
    const available = Math.max(
      160,
      boardWidth - horizontalSafety - spacesWidth - gapsWidth
    );
    const minimum = isMobile ? 12 : 18;

    return Math.max(minimum, Math.min(42, Math.floor(available / totalLetters)));
  }

  function applyCellSize() {
    game.style.setProperty("--cell-size", calculateCellSize() + "px");
  }

  function createBoard() {
    board.innerHTML = "";

    for (let rowIndex = 0; rowIndex < MAX_ATTEMPTS; rowIndex++) {
      const row = document.createElement("div");
      row.className = "nn-scientist-row";
      row.dataset.row = String(rowIndex);

      wordLengths.forEach(function (wordLength, wordIndex) {
        const group = document.createElement("div");
        group.className = "nn-scientist-word";
        group.style.gridTemplateColumns =
          "repeat(" + wordLength + ", var(--cell-size))";

        for (let i = 0; i < wordLength; i++) {
          const cell = document.createElement("div");

          const variant =
            (rowIndex * 5 + wordIndex * 3 + i * 2) % 8;

          cell.className =
            "nn-scientist-cell nn-sketch-" + variant;

          group.appendChild(cell);
        }

        row.appendChild(group);

        if (wordIndex < wordLengths.length - 1) {
          const spacer = document.createElement("div");
          spacer.className = "nn-scientist-space";
          spacer.textContent = "·";
          spacer.title = "Espacio";
          spacer.setAttribute("aria-label", "espacio");
          row.appendChild(spacer);
        }
      });

      board.appendChild(row);
    }
  }

  function readState() {
    try {
      const saved = JSON.parse(localStorage.getItem(storageKey));

      if (
        saved &&
        Array.isArray(saved.guesses) &&
        ["playing", "won", "lost"].includes(saved.status)
      ) {
        return {
          guesses: saved.guesses.slice(0, MAX_ATTEMPTS),
          status: saved.status
        };
      }
    } catch (error) {}

    return {
      guesses: [],
      status: "playing"
    };
  }

  function saveState(state) {
    try {
      localStorage.setItem(storageKey, JSON.stringify(state));
    } catch (error) {}
  }

  function validateGuess(rawValue) {
    const guess = normalizeName(rawValue);

    if (!guess) {
      return {
        ok: false,
        error: "Escribe un nombre antes de probar."
      };
    }

    if (!/^[A-ZÑ ]+$/.test(guess)) {
      return {
        ok: false,
        error: "Usa solo letras y espacios."
      };
    }

    const words = guess.split(" ");

    if (
      words.length !== wordLengths.length ||
      words.some(function (word, index) {
        return word.length !== wordLengths[index];
      })
    ) {
      return {
        ok: false,
        error:
          "El nombre debe tener la forma " +
          wordLengths.join(" + ") +
          " letras."
      };
    }

    return {
      ok: true,
      normalized: guess,
      letters: words.join("")
    };
  }

  function scoreWord(guessWord, answerWord) {
    const states = new Array(answerWord.length).fill("absent");
    const remaining = Object.create(null);

    for (let i = 0; i < answerWord.length; i++) {
      if (guessWord[i] === answerWord[i]) {
        states[i] = "correct";
      } else {
        const letter = answerWord[i];
        remaining[letter] = (remaining[letter] || 0) + 1;
      }
    }

    for (let i = 0; i < guessWord.length; i++) {
      if (states[i] === "correct") {
        continue;
      }

      const letter = guessWord[i];

      if (remaining[letter] > 0) {
        states[i] = "present";
        remaining[letter] -= 1;
      }
    }

    return states;
  }

  function scoreGuess(guess) {
    const guessWords = guess.split(" ");

    return answerWords.reduce(function (states, answerWord, wordIndex) {
      return states.concat(
        scoreWord(guessWords[wordIndex] || "", answerWord)
      );
    }, []);
  }

  function paintRow(rowIndex, guess, animate) {
    const row = board.querySelector('[data-row="' + rowIndex + '"]');

    if (!row) {
      return;
    }

    const letters = guess.replace(/ /g, "");
    const scores = scoreGuess(guess);
    const cells = row.querySelectorAll(".nn-scientist-cell");

    cells.forEach(function (cell, index) {
      cell.textContent = letters[index] || "";
      cell.classList.add("filled", scores[index]);

      if (animate) {
        window.setTimeout(function () {
          cell.classList.add("reveal");
        }, index * 35);
      }
    });
  }

  function fillProfile() {
    photo.src = scientist.image;
    photo.alt = scientist.fullName;
    scientistName.textContent = scientist.fullName;
    bio.innerHTML = scientist.bio;
    more.href = scientist.url;

    photoCredit.textContent = "";

    if (scientist.imageCredit) {
      photoCredit.appendChild(
        document.createTextNode("Imagen: " + scientist.imageCredit)
      );

      if (scientist.imageLicense) {
        photoCredit.appendChild(document.createTextNode(" · "));

        if (scientist.imageLicenseUrl) {
          const licenseLink = document.createElement("a");
          licenseLink.href = scientist.imageLicenseUrl;
          licenseLink.target = "_blank";
          licenseLink.rel = "noopener noreferrer";
          licenseLink.textContent = scientist.imageLicense;
          photoCredit.appendChild(licenseLink);
        } else {
          photoCredit.appendChild(
            document.createTextNode(scientist.imageLicense)
          );
        }
      }

      if (scientist.imageSourceUrl) {
        photoCredit.appendChild(document.createTextNode(" · "));

        const sourceLink = document.createElement("a");
        sourceLink.href = scientist.imageSourceUrl;
        sourceLink.target = "_blank";
        sourceLink.rel = "noopener noreferrer";
        sourceLink.textContent = "Fuente";
        photoCredit.appendChild(sourceLink);
      }

      photoCredit.hidden = false;
    } else {
      photoCredit.hidden = true;
    }
  }

  function showResult(status, attempts) {
    fillProfile();
    result.hidden = false;

    if (status === "won") {
      resultHeading.innerHTML =
        "¡La encontraste! Era <strong>" +
        scientist.answer +
        "</strong>. La has acertado en " +
        attempts +
        (attempts === 1 ? " intento." : " intentos.");
    } else {
      resultHeading.innerHTML =
        "Esta vez no pudo ser. La científica era <strong>" +
        scientist.answer +
        "</strong>.";
    }
  }

  function updateControls(state) {
    const finished = state.status !== "playing";

    input.disabled = finished;
    submit.disabled = finished;

    if (finished) {
      counter.textContent =
        state.status === "won"
          ? "Partida completada"
          : MAX_ATTEMPTS + " de " + MAX_ATTEMPTS + " intentos";
    } else {
      counter.textContent =
        "Intento " +
        (state.guesses.length + 1) +
        " de " +
        MAX_ATTEMPTS;
    }
  }

  function renderState(state) {
    applyCellSize();
    createBoard();

    state.guesses.forEach(function (guess, index) {
      paintRow(index, guess, false);
    });

    if (state.status === "won" || state.status === "lost") {
      showResult(state.status, state.guesses.length);
    } else {
      result.hidden = true;
      resultHeading.textContent = "";
    }

    updateControls(state);
  }

  let state = readState();
  renderState(state);

  window.addEventListener("resize", function () {
    applyCellSize();
  });

  form.addEventListener("submit", function (event) {
    event.preventDefault();

    if (state.status !== "playing") {
      return;
    }

    message.textContent = "";

    const validation = validateGuess(input.value);

    if (!validation.ok) {
      message.textContent = validation.error;
      return;
    }

    const rowIndex = state.guesses.length;

    state.guesses.push(validation.normalized);
    paintRow(rowIndex, validation.normalized, true);

    if (validation.normalized === answer) {
      state.status = "won";
    } else if (state.guesses.length >= MAX_ATTEMPTS) {
      state.status = "lost";
    }

    saveState(state);
    updateControls(state);

    if (state.status !== "playing") {
      window.setTimeout(function () {
        showResult(state.status, state.guesses.length);
        result.scrollIntoView({
          behavior: "smooth",
          block: "nearest"
        });
      }, 430);

      return;
    }

    input.value = "";
    input.focus();
  });


})();
</script>
