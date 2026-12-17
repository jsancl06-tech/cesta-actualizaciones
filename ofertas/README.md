# Ofertas de la semana para Cesta

Las escribe cada semana una tarea programada de Claude (busca en las webs y folletos oficiales de cada supermercado).
La app las lee de aquí, gratis y sin gastar Gemini.

Un archivo por zona: `ES-leon.json`, `ES-madrid.json`, `IT-san-benedetto-del-tronto.json` (nombre = país + ciudad en minúsculas, sin tildes, guiones).

```json
{
  "updated": "2026-12-17T10:00:00Z",
  "zone": "León",
  "chains": {
    "lidl": {
      "validez": "del 15 al 21 de diciembre",
      "ofertas": [
        { "nombre": "Aceite de oliva virgen extra 1 L", "marca": "Primadonna", "precio": 4.99, "antes": 6.49,
          "formato": "1 L", "promo": "", "hasta": "2026-12-21", "categoria": "despensa" }
      ],
      "fuentes": [{ "title": "Lidl · Ofertas", "uri": "https://www.lidl.es/..." }]
    }
  }
}
```

Ids de cadena: lidl, mercadona, lupa, aldi, carrefour, dia, alcampo, eroski, gadis, alimerka, froiz, coviran, bm, elarbol, ahorramas (ES);
lidl, conad, coop, eurospin, aldi, tigre, despar, md, esselunga, carrefour, penny, siconte, pam, famila, todis, crai (IT).
Categorías: fruta, carne, pescado, lacteos, panaderia, despensa, bebidas, congelados, limpieza, higiene, otros.

## Precios normales («cesta básica»)

Para el comparador, cada cadena lleva también `precios`: el precio normal (sin oferta) de unos 40 productos básicos,
marca propia y formato habitual. Se rellena poco a poco; si un precio no se encuentra en una fuente actual, se deja fuera.

```json
"precios": [
  { "item": "Leche entera", "producto": "Leche entera Hacendado", "precio": 0.97, "formato": "1 L", "por_unidad": 0.97, "unidad": "l" }
]
```

Lista de básicos: leche entera, leche semidesnatada, huevos (docena), pan de molde, barra de pan, aceite de oliva virgen extra 1 L,
aceite de girasol 1 L, arroz 1 kg, macarrones 500 g, espaguetis 500 g, harina 1 kg, azúcar 1 kg, sal, tomate frito, atún en lata,
garbanzos cocidos, lentejas, yogur natural (pack 4), queso en lonchas, mantequilla, jamón cocido, pechuga de pollo, carne picada,
plátanos, manzanas, naranjas, tomates, cebollas, patatas, zanahorias, pimiento rojo, pimiento verde, lechuga, ajos,
café molido, agua 1,5 L, cerveza lata, papel higiénico, detergente, lavavajillas.
