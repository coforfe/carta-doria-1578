"""Tabla de Génova de 1577, la parte que usa esta carta. NO ES NUESTRA y no se ha cambiado ningún valor.
Fuente: Cyphersolver, targets/genova1580/idiaquez1577 (Brice Dudout) y su carpeta doria1577 (key.tsv), con valores de coforfe (avisos 5492 y 5632) y de la carpeta doria1577.
Única añadidura: la letra suelta «x», que vale x (renglones 1.11, 1.19 y 2.04)."""
import re
BASE = {"6": "d", "7": "c", ".7": "ch", "8": "b", "11": "g", "12": "h", "13": "j", "14": "j", "15": "l", "16": "m", "17": "n", "20": "p", "21": "qu", "22": "r", "23": "s", "24": "t",
        "25": "v", "27": "x", "28": "y", "29": "z", "2": "f", "30": "br", "32": "dr", "31": "cr", "35": "pr", "36": "tr", **{c: c for c in "bcdfghlmnprstvxyz"}, "S": "s", "q": "qu"}
VOCAL = {"10": "a", "4": "e", "18": "o", "a": "a", "e": "e", "o": "o"}
MARCA = {"+": "a", ".": "e", "i": "i", "o": "o", "u": "u"}
SOBRE = {"^": "n", "_": "s", "v": "r", "'": "l", "`": "m"}
PALABRA = {"Zom": "para", "Zum": "para que", "Lo": "cosa", "de": "como", "1x": "particular"}

def lee(g):
    """Valor de un signo; «» si está anulado."""
    g = g.rstrip("?")
    if "²" in g: return ""
    if g in PALABRA: return PALABRA[g]
    m = re.fullmatch(r"(\.?\d+|[A-Za-z])(:?)([+.iou]?)(=?)([\^_v'`]?)", g) or re.fullmatch(r"(\.?\d+|[A-Za-z])()([+.iou]?)()([\^_v'`]?)([+.iou]?)", g)
    if not m: raise ValueError(g)
    b, dos, mar, raya, sob = m.groups()[:5]
    cola = SOBRE.get(sob, "")
    if b in VOCAL and not mar: return VOCAL[b] + cola
    c = BASE[b]
    if raya: c = c.replace("r", "l")
    if dos: c = "ñ" if c == "n" else c[0] + c
    v = MARCA.get(mar, "")
    if b in ("13", "14") and not v: c = "y"  # j/i sin vocal: «yn», «ym», «ys»
    return c + v + cola
