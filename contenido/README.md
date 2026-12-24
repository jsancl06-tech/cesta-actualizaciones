# Contenido semanal de La cesta

`semana.json` es lo que la app enseña sin clave ni cuota: menús ya hechos y recetas, en español, italiano e inglés.
Se renueva los miércoles para la semana siguiente. Antes de publicarlo: `python3 contenido/comprobar.py`.

- `updated`: fecha y hora ISO en UTC. `semana`: lunes (AAAA-MM-DD) para el que están pensados los menús.
- `ingredientes`: `clave → {es, it, en, cat, tiene}`. Los nombres son los del súper («Ajo», no «dientes de ajo»).
  `cat`: fruta, carne, pescado, lacteos, panaderia, despensa, bebidas, congelados.
  `tiene`: gluten, lacteo, huevo, carne, cerdo, pescado, marisco, frutos_secos, picante. **De aquí salen los filtros de alergias y dietas: ante la duda, se pone.** (Caldos y curry llevan gluten por si acaso; el cerdo lleva `carne` y `cerdo`.)
- `unidades` y `etiquetas`: palabra en español → `{it, en}`. `g`, `kg`, `ml`, `l` y vacío no hacen falta.
- `recetas`: `{id, alta, raciones: 2, minutos, momento: [comida, cena], dificultad: facil|media|dificil, aparatos, etiquetas, ingredientes: [[clave, cantidad o null, unidad]], wiki, es, it, en}`.
  `alta`: lunes de la edición en que entró (la app marca «Nueva» las de la última). `es`/`it`/`en`: `{nombre, nota, pasos}`, con el mismo número de pasos.
  `aparatos`: fuegos, horno, airfryer, microondas, ollarapida, ollalenta, robot, batidora.
  `wiki`: `[idioma, título]` del artículo de Wikipedia de ESE plato, cuya foto principal lo enseña; si no hay, `null`.
  El `id` no cambia nunca: así la app sabe si ya la tienes guardada.
- `menus`: `temporada`, `rapido` (todo en 30 min o menos) y `vegetariano`: 7 días de `[comida, cena]`, sin repetir plato dentro del menú.
