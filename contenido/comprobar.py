"""Comprueba contenido/semana.json antes de publicarlo. Uso: python3 contenido/comprobar.py"""
import json, os, sys, datetime
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'semana.json')
d = json.load(open(p, encoding='utf-8'))
E = []
def ok(c, m):
    if not c: E.append(m)
L = ('es', 'it', 'en')
CATS = 'fruta carne pescado lacteos panaderia despensa bebidas congelados limpieza higiene otros'.split()
TIENE = 'gluten lacteo huevo carne cerdo pescado marisco frutos_secos picante'.split()
APAR = 'fuegos horno airfryer microondas ollarapida ollalenta robot batidora'.split()
UNI = ['', 'g', 'kg', 'ml', 'l'] + list(d['unidades'])
ok(datetime.date.fromisoformat(d['semana']).weekday() == 0, 'semana no es lunes')
datetime.datetime.fromisoformat(d['updated'].replace('Z', '+00:00'))
for k, i in d['ingredientes'].items():
    ok(all(i.get(l) for l in L), f'ingrediente {k}: falta un idioma')
    ok(i['cat'] in CATS and all(x in TIENE for x in i['tiene']), f'ingrediente {k}: categoría o «tiene»')
for t in ('unidades', 'etiquetas'):
    for k, v in d[t].items(): ok(v.get('it') and v.get('en'), f'{t} {k}: falta un idioma')
ids = [r['id'] for r in d['recetas']]
ok(len(ids) == len(set(ids)), 'recetas repetidas')
for r in d['recetas']:
    i = r['id']
    ok(1 <= len(r['momento']) and set(r['momento']) <= {'comida', 'cena'}, f'{i}: momento')
    ok(r['dificultad'] in ('facil', 'media', 'dificil') and set(r['aparatos']) <= set(APAR), f'{i}: dificultad o aparatos')
    ok(5 <= r['minutos'] <= 240 and r['raciones'] >= 1, f'{i}: minutos o raciones')
    ok(all(e in d['etiquetas'] for e in r['etiquetas']), f'{i}: etiqueta sin traducir')
    ok(len(r['ingredientes']) >= 2, f'{i}: pocos ingredientes')
    for k, n, u in r['ingredientes']:
        ok(k in d['ingredientes'], f'{i}: ingrediente {k} no existe')
        ok(u in UNI, f'{i}: unidad {u}')
        ok(n is None or n > 0, f'{i}: cantidad de {k}')
    ok(len({len(r[l]['pasos']) for l in L}) == 1 and len(r['es']['pasos']) >= 2, f'{i}: pasos distintos según el idioma')
    ok(all(r[l]['nombre'] and all(r[l]['pasos']) for l in L), f'{i}: textos vacíos')
by = {r['id']: r for r in d['recetas']}
ok(len(d['menus']) >= 2, 'menos de 2 menús')
for m in d['menus']:
    ok(len(m['dias']) == 7 and all(len(x) == 2 for x in m['dias']), f"menú {m['id']}: no son 7 días de comida y cena")
    fl = [x for dia in m['dias'] for x in dia]
    ok(len(fl) == len(set(fl)), f"menú {m['id']}: repite plato")
    ok(all(m[l]['titulo'] and m[l]['texto'] for l in L), f"menú {m['id']}: textos")
    for c, n in m['dias']:
        ok(c in by and 'comida' in by[c]['momento'], f"menú {m['id']}: {c} no es de comida")
        ok(n in by and 'cena' in by[n]['momento'], f"menú {m['id']}: {n} no es de cena")
    tiene = {t for x in fl if x in by for k, _, _ in by[x]['ingredientes'] for t in d['ingredientes'][k]['tiene']}
    if m['id'] == 'vegetariano': ok(not tiene & {'carne', 'cerdo', 'pescado', 'marisco'}, 'el menú vegetariano lleva carne o pescado')
    if m['id'] == 'rapido': ok(all(by[x]['minutos'] <= 30 for x in fl if x in by), 'el menú rápido pasa de 30 min')
usados = {k for r in d['recetas'] for k, _, _ in r['ingredientes']}
sobran = set(d['ingredientes']) - usados
if sobran: print('aviso, ingredientes sin usar:', ', '.join(sorted(sobran)))
print('\n'.join(E) if E else f"BIEN: {len(ids)} recetas, {len(d['menus'])} menús, semana {d['semana']}, {os.path.getsize(p) // 1024} KB")
sys.exit(bool(E))
