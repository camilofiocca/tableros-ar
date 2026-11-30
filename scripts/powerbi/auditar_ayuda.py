"""Audita los textos de ayuda "?" de un tablero guardado como PBIP.

Uso:
    python scripts/powerbi/auditar_ayuda.py powerbi/macro docs/ayuda_macro.json
    python scripts/powerbi/auditar_ayuda.py powerbi/macro --exportar docs/ayuda_macro.json

Controla, para cada visual que tiene texto en el "?" del encabezado
(visual.visualContainerObjects.visualHeaderTooltip[0].properties.text):
  1. que empiece con "Qué es:";
  2. que tenga las cinco partes: Qué es / Qué muestra / Cómo leerlo / Comparación / Fuente;
  3. que no haya textos repetidos entre visuales (un repetido delata que se corrió al vecino);
  4. si se pasa un JSON de referencia, que cada visual coincida con su texto guardado
     y que no falten ni sobren visuales.

Sale con código 1 si encuentra algún problema (sirve para un chequeo automático).
"""
import argparse
import glob
import json
import os
import sys
from collections import Counter

PARTES = ["Qué es:", "Qué muestra", "Cómo leerlo:", "Comparación:", "Fuente:"]


def leer_pbip(carpeta):
    reportes = glob.glob(os.path.join(carpeta, "*.Report"))
    if len(reportes) != 1:
        sys.exit(f"Esperaba una sola carpeta *.Report en {carpeta}, encontré {len(reportes)}")
    pages_dir = os.path.join(reportes[0], "definition", "pages")
    orden = json.load(open(os.path.join(pages_dir, "pages.json"), encoding="utf-8"))["pageOrder"]
    filas = []
    for i, pid in enumerate(orden):
        pagina = json.load(open(os.path.join(pages_dir, pid, "page.json"), encoding="utf-8"))["displayName"]
        for f in glob.glob(os.path.join(pages_dir, pid, "visuals", "*", "visual.json")):
            v = json.load(open(f, encoding="utf-8"))
            try:
                lit = v["visual"]["visualContainerObjects"]["visualHeaderTooltip"][0]["properties"]["text"]["expr"]["Literal"]["Value"]
            except (KeyError, IndexError, TypeError):
                continue
            texto = lit[1:-1].replace("''", "'")  # el literal viene entre comillas simples
            pos = v.get("position", {})
            filas.append({
                "pagina": pagina, "visual": v["name"], "tipo": v["visual"].get("visualType"),
                "x": round(pos.get("x", 0), 1), "y": round(pos.get("y", 0), 1),
                "texto": texto, "_orden": i,
            })
    filas.sort(key=lambda r: (r["_orden"], r["y"], r["x"]))
    for r in filas:
        r.pop("_orden")
    return filas


def auditar(filas, referencia=None):
    problemas = []
    for r in filas:
        t = r["texto"]
        if not t.startswith("Qué es:"):
            problemas.append(f"[no empieza con 'Qué es:'] {r['pagina']} / {r['visual']}")
        faltan = [p for p in PARTES if p not in t]
        if faltan:
            problemas.append(f"[faltan partes {faltan}] {r['pagina']} / {r['visual']}")
    for texto, n in Counter(r["texto"] for r in filas).items():
        if n > 1:
            quienes = [f"{r['pagina']}/{r['visual']}" for r in filas if r["texto"] == texto]
            problemas.append(f"[texto repetido x{n}] {', '.join(quienes)}")
    if referencia is not None:
        ref = {(r["pagina"], r["visual"]): r["texto"] for r in referencia}
        act = {(r["pagina"], r["visual"]): r["texto"] for r in filas}
        for k in sorted(ref.keys() - act.keys()):
            problemas.append(f"[falta en el PBIP] {k[0]} / {k[1]}")
        for k in sorted(act.keys() - ref.keys()):
            problemas.append(f"[nuevo, no está en la referencia] {k[0]} / {k[1]}")
        for k in sorted(ref.keys() & act.keys()):
            if ref[k] != act[k]:
                problemas.append(f"[texto distinto a la referencia] {k[0]} / {k[1]}")
    return problemas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pbip", help="carpeta del PBIP (por ejemplo powerbi/macro)")
    ap.add_argument("referencia", nargs="?", help="JSON de referencia (por ejemplo docs/ayuda_macro.json)")
    ap.add_argument("--exportar", help="guardar los textos actuales en este JSON")
    a = ap.parse_args()

    filas = leer_pbip(a.pbip)
    ref = None
    if a.referencia:
        ref = json.load(open(a.referencia, encoding="utf-8"))
        # compatibilidad con el formato del 24/11 (claves page/name/type/text)
        ref = [{"pagina": r.get("pagina", r.get("page")), "visual": r.get("visual", r.get("name")),
                "texto": r.get("texto", r.get("text"))} for r in ref]

    por_pagina = Counter(r["pagina"] for r in filas)
    print(f"Visuales con '?': {len(filas)}")
    for p, n in por_pagina.items():
        print(f"  {p}: {n}")

    problemas = auditar(filas, ref)
    if problemas:
        print(f"\n{len(problemas)} problema(s):")
        for p in problemas:
            print("  - " + p)
    else:
        print("\nOK: todos empiezan con 'Qué es:', tienen las cinco partes, no hay repetidos"
              + (" y coinciden con la referencia." if ref is not None else "."))

    if a.exportar:
        with open(a.exportar, "w", encoding="utf-8") as f:
            json.dump(filas, f, ensure_ascii=False, indent=1)
        print(f"Exportado: {a.exportar}")
    sys.exit(1 if problemas else 0)


if __name__ == "__main__":
    main()
