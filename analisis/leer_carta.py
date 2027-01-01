"""Aplica la tabla a la copia, renglón por renglón, y cuenta palabras. Uso: python3 -I analisis/leer_carta.py ."""
import collections, json, sys; sys.dont_write_bytecode = True
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); from tabla_genova_1577 import lee, PALABRA
DUDOSAS = {("1.20", "vo_?")}  # letra v («vos») o un 20 («pos»); el sentido pide «vos»
fila, palabras, signos, anul, abierta = [], [], [], [], None
for l in (R / "transcripcion/carta_v1.txt").read_text(encoding="utf8").splitlines():
    if not l or l[0] == "#": continue
    n, t = l.split(" ", 1); sal = []
    while "{" in t:
        a, r = t.split("{", 1); c, z = r.split("}", 1); t = a + "\x00" + c.replace(" ", "\x01") + z
    for w in t.split():
        if w[0] == "\x00": sal.append("[" + w[1:].replace("\x01", " ") + "]"); continue
        if w == "/": sal.append("/"); continue
        sigue = w.endswith("·"); gs = [g for g in w.split("·") if g]; signos += gs
        if all("²" in g for g in gs): anul += gs; sal.append("(" + " ".join(gs) + ")"); continue
        s = "".join(lee(g) for g in gs); sal.append(s + ("-" if sigue else ""))
        d = (n, w) in DUDOSAS
        if abierta: palabras[-1]["texto"] += s; palabras[-1]["dudosa"] |= d
        else: palabras.append(dict(renglon=n, texto=s, dudosa=d))
        abierta = sigue
    fila.append(n + " " + " ".join(sal))
(R / "resultados/renglones.txt").write_text("\n".join(fila) + "\n", encoding="utf8")
dud = [p for p in palabras if p["dudosa"]]
r = dict(signos=len(signos), signos_distintos=len(set(signos)), signos_anulados=anul, palabras_en_cifra=len(palabras), seguras=len(palabras) - len(dud), dudosas=dud, sin_leer=0,
         palabras_en_codigo=dict(collections.Counter(g for g in signos if g in PALABRA)))
(R / "resultados/recuento.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
print("\n".join(fila)); print(json.dumps(r, ensure_ascii=False))
