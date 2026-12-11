"""
Convierte InformeProductos.xlsx en productos.json para publicar precios nuevos.

Uso:
    pip install openpyxl
    python actualizar_listado.py InformeProductos.xlsx

Luego sube el productos.json nuevo a GitHub (reemplazando el anterior).
Todos los celulares toman los precios nuevos la próxima vez que abren la página con internet.
"""
import datetime
import json
import sys

import openpyxl


def norm(s):
    import unicodedata
    s = unicodedata.normalize("NFD", str(s or "")).encode("ascii", "ignore").decode().lower().strip()
    return s


def main(path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    rows = list(wb.active.iter_rows(values_only=True))
    head = [norm(h) for h in rows[0]]

    def col(*names):
        for i, h in enumerate(head):
            if any(h == n for n in names):
                return i
        for i, h in enumerate(head):
            if any(n in h for n in names):
                return i
        return -1

    i_cod, i_bar, i_desc = col("codigo"), col("codigo de barra", "barra"), col("descripcion")
    i_gr, i_pr = col("grupo"), col("p.bruto", "precio")
    if i_desc < 0 or i_pr < 0:
        sys.exit("No encontré las columnas Descripción y P.Bruto")

    def num(v):
        if isinstance(v, (int, float)):
            return round(v)
        v = str(v or "").replace("$", "").replace(" ", "").replace(".", "").replace(",", ".")
        try:
            return round(float(v))
        except ValueError:
            return 0

    def txt(r, i):
        if i < 0 or r[i] is None:
            return ""
        v = r[i]
        if isinstance(v, float) and v.is_integer():
            v = int(v)
        return str(v).strip()

    productos = []
    for r in rows[1:]:
        desc = txt(r, i_desc)
        if not desc:
            continue
        productos.append([txt(r, i_cod), txt(r, i_bar), desc, txt(r, i_gr), num(r[i_pr])])

    data = {"fecha": datetime.date.today().isoformat(), "origen": path.split("/")[-1].split("\\")[-1], "productos": productos}
    with open("productos.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    print(f"productos.json generado con {len(productos)} productos")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "InformeProductos.xlsx")
