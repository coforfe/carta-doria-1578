"""Compara la lectura de 1411,238 (resultados/renglones.txt) con la minuta en claro 1411,237. Uso: python3 -I analisis/comparar_minuta.py ."""
import difflib, json, pathlib, re, sys, unicodedata
raiz = pathlib.Path(sys.argv[1])
def junta(t):
    t = re.sub(r"\([^()]*²\)", " ", t); t = re.sub(r"\[[^\]]*\]", " ", t); t = t.replace("(", "").replace(")", "")
    t = re.sub(r"[/.,]", " ", t); return re.sub(r"\s+", " ", t).strip()
def llana(t):
    t = unicodedata.normalize("NFD", t.lower().replace("ñ", "N")); t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    for a, b in (("rr", "r"), ("ss", "s"), ("v", "u"), ("y", "i"), ("qu", "q"), ("cu", "q"), ("sobre ello", "sobrello"), ("sehan", "sean")): t = t.replace(a, b)
    return t
car = ""
for l in (raiz / "resultados/renglones.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"\d+\.\d+ (.*)", l)
    if m: x = m[1].rstrip(); car += x[:-1] if x.endswith("-") else x + " "
mi = []; on = False
for l in (raiz / "transcripcion/minuta_1411_237.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("#"): continue
    if l.startswith("@"): on = l.startswith("@cifra"); continue
    if on: mi.append(l)
A, B = junta(car).split(), junta(" ".join(mi)).split()
a, b = "".join(map(llana, A)), "".join(map(llana, B))
S = difflib.SequenceMatcher(None, a, b, autojunk=False); ig = sum(x.size for x in S.get_matching_blocks())
P = difflib.SequenceMatcher(None, [llana(x) for x in A], [llana(x) for x in B], autojunk=False)
dif = [(" ".join(A[i:j]), " ".join(B[k:l])) for o, i, j, k, l in P.get_opcodes() if o != "equal"]
r = {"palabras_lectura": len(A), "palabras_minuta": len(B), "letras_lectura": len(a), "letras_minuta": len(b), "letras_iguales": ig, "letras_iguales_%": round(100 * ig / len(a), 1),
     "diferencias_palabra": [{"lectura": x, "minuta": y} for x, y in dif]}
(raiz / "resultados/comparacion_minuta.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print(json.dumps(r, ensure_ascii=False, indent=1))
