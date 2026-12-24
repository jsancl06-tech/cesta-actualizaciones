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
  En semanas con una fiesta señalada (Nochevieja, Reyes, Semana Santa, Navidad…) se añade un cuarto menú con `id: "fiestas"` y título corto (el nombre de la fiesta, una o dos palabras): una semana ligera con su comida o cena especial el día que toca. Se quita la semana siguiente. Con cuatro menús, ninguna palabra de los títulos pasa de 10 letras (el vegetariano se llama «Veggie» esa semana).
- Los postres no van en `semana.json`: la app busca sustitutos de comida y cena entre todas sus recetas.

## Fiestas

`fiestas.json` alimenta el «Menú de fiesta» de la app (desde la 2.8). Mismo formato de `ingredientes`, `unidades`, `etiquetas` y `recetas` (aquí las raciones pueden ser 6 u 8, y sí hay postres), `menus: []`, y además:

- `fiestas`: `{id, fecha?: "MM-DD", momento, hora: "HH:MM", titulo, texto, platos: [{curso: entrante|principal|postre, ids, it?}], extras?: [[clave, cantidad por persona, unidad]]}`. En `ids`, la mejor opción primero y siempre alguna vegetariana; `it` cambia el orden para Italia.
- `antes`: `id de receta → {dias, es, it, en}`: qué se puede dejar hecho y cuántos días antes.
- No hace falta tocarlo cada semana: solo al acercarse una fiesta que no esté. Las recetas con huevo crudo no se incluyen, y la carne lleva su temperatura o el punto.
