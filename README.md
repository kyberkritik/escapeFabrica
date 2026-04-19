# 🏭 Escape de la Fábrica — Edición Móvil 📱

Versión adaptada para **celular y tablet** del juego original. Pensada para jugarse con las dos manos: joystick virtual a la izquierda y botón de poder a la derecha (estilo Roblox).

> ¿Buscas la versión de escritorio con teclado? Está en la rama [`main`](../../tree/main).

## 🎮 El juego

Eres un agente del FBI atrapado en la Fábrica CyberDyne. Un robot con programación fallida se ha vuelto loco y quiere eliminarte a ti y a tu equipo. Tu misión: **sobrevivir 3 minutos y 40 segundos** hasta que las puertas de emergencia se abran.

- Recoge poderes (EMP, velocidad, escudo, trampa) para defenderte.
- Protege a tu equipo de 5 agentes, cada uno con su propia personalidad e IA.
- El robot se vuelve más rápido y agresivo conforme pasa el tiempo.

### Controles táctiles

- **Joystick virtual (abajo izquierda)** — Mueve al agente en cualquier dirección. Es analógico: cuanto más lejos del centro empujas, más rápido te mueves.
- **Botón "PODER" (abajo derecha)** — Usa el poder que tengas equipado. Brilla y se colorea cuando hay un poder listo para activar.
- **Botón "INICIAR / REINICIAR" (arriba derecha)** — Empieza una partida o reinicia tras game over.
- **Botón "SONIDO / MUDO" (arriba izquierda)** — Silencia o reactiva el audio.

El teclado (Flechas/WASD, Espacio, Enter) sigue funcionando si conectas uno o juegas en el escritorio.

### Diseño de los controles

- **Pointer Events** para soportar a la vez ratón y multi-touch (un dedo en el joystick mientras el otro pulsa el poder).
- **Joystick analógico** con zona muerta del 15 % para evitar derivas y cabezal limitado al radio de la base.
- **Overlay HTML/CSS** sobre el canvas (no se redibuja en cada frame) para que el rendimiento no caiga en móviles modestos.
- **`touch-action: none`** y meta viewport bloqueado para evitar zooms accidentales y scroll mientras juegas.
- **Áreas seguras (`env(safe-area-inset-*)`)** respetadas para iPhone con notch.
- Audio se inicializa en el primer toque (requisito de iOS Safari y Chrome móvil).

## 🛠 Cómo se hizo

Este juego nació de una idea de **Aarón** y fue desarrollado mediante vibe coding con **Claude**. La adaptación móvil mantiene un único archivo HTML, sin dependencias.

## 🚀 Cómo jugar

Abre `index.html` en cualquier navegador moderno (Safari iOS, Chrome Android, etc.). Para mejor experiencia añade el sitio a la pantalla de inicio: arranca a pantalla completa.

Recomendado **horizontal (landscape)**, pero funciona también en vertical.
