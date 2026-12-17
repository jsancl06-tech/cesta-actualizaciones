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
