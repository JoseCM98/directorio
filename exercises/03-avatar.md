# Avatares para los contactos

Equipo:

Quiero que cada contacto tenga un avatar, tanto en el listado como en la ficha de
detalle. Lineamientos:

**Por defecto — iniciales generadas.**
- Mostrar las iniciales del contacto (p. ej. `JP` para Juan Pérez; para empresas,
  las primeras letras de la razón social).
- Color de fondo derivado *determinísticamente* del nombre: el mismo contacto
  siempre obtiene el mismo color, en cualquier sesión y máquina. Nada de
  aleatoriedad en tiempo de render.
- Es el fallback permanente: ningún contacto debe quedar sin avatar ni mostrar un
  hueco roto.

**Opcional — foto subida.**
- Permitir subir una foto que reemplace las iniciales.
- Solo imágenes, con un límite de tamaño razonable (definan el número y háganlo
  cumplir).

**Restricciones (no negociables):**
- Nada de servicios externos: ni S3, ni Gravatar, ni CDNs. La app se basta a sí misma.
- Mantenerlo simple.

**Lo que les dejo a ustedes:**
- *Dónde* se guarda la foto — BLOB en la propia base SQLite vs. carpeta en disco
  con el path en la DB — es decisión del equipo. Cada opción tiene su trade-off;
  elijan y déjenme una línea justificando por qué. No lo resuelvan en automático.

**Cómo lo verifico:** el listado con avatares de iniciales coloreadas, un contacto
con foto subida, y que al recargar la página el color no cambie.

— CTO
