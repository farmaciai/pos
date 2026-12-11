# Punto de Venta Lite

Página web para vender desde el celular: escanea el código de barras con la cámara, pide cantidad y descuento, calcula el total, guarda la venta con vendedor y forma de pago, y la envía por WhatsApp.

Funciona en Chrome (Android) y Safari (iPhone). No necesita servidor ni base de datos: se aloja gratis en GitHub Pages.

## Contenido

| Archivo | Para qué sirve |
|---|---|
| `index.html` | La aplicación completa |
| `productos.json` | Listado de productos y precios (10.149 productos de InformeProductos.xlsx) |
| `vendor/` | Lector de códigos de barras y lector de Excel (incluidos, sin depender de internet externo) |
| `sw.js`, `manifest.json`, `icon-*.png` | Permiten instalarla como app y usarla sin conexión |
| `actualizar_listado.py` | Convierte un InformeProductos.xlsx nuevo en `productos.json` |

## Publicar en GitHub Pages (una sola vez)

1. Crea una cuenta gratis en https://github.com/signup.
2. Arriba a la derecha, **+ → New repository**. Nombre, por ejemplo `pos`. Márcalo como **Public** (GitHub Pages gratis requiere repositorio público). Crea el repositorio.
3. En el repositorio vacío, haz clic en **uploading an existing file**. Arrastra **todo el contenido de esta carpeta** (incluida la carpeta `vendor`), no el ZIP. Abajo, **Commit changes**.
4. Ve a **Settings → Pages**. En *Build and deployment*: Source = **Deploy from a branch**, Branch = **main** / **(root)** → **Save**.
5. Espera 1–2 minutos. La dirección queda así: `https://TU-USUARIO.github.io/pos/`.

> Ojo: al ser repositorio público, cualquiera con el enlace puede ver el listado de precios. Las **ventas no se suben** a ninguna parte: quedan en cada celular.

## Primer uso en cada celular

1. Abre la dirección en Chrome (Android) o Safari (iPhone).
2. **Instálala:** menú ⋮ → *Agregar a pantalla de inicio* (Android) o Compartir → *Agregar a inicio* (iPhone). Queda como una app.
3. En **Ajustes**:
   - **Vendedor fijo en este celular**: Carlos o Verónica (o "preguntar en cada venta" si el celular es compartido).
   - **Número de WhatsApp** donde llegan las ventas (ej. `56912345678`). Si lo dejas vacío, WhatsApp te deja elegir contacto o grupo cada vez (sirve para mandar a un grupo "Ventas").
   - Nombre del local, redondeo de efectivo y si quieres que pida cantidad al escanear.
4. La primera vez que toques "escanear", acepta el permiso de cámara.

## Cómo se usa

- **Vender**: toca el recuadro verde para abrir la cámara y apunta al código. Si lo encuentra, pide cantidad, descuento (en % o $) y te deja cambiar el precio. Si no lo encuentra, ofrece buscarlo por nombre o venderlo como *producto libre*. La búsqueda acepta partes de palabras, sin tildes, por nombre, código interno o código de barras.
- **Cobrar**: eliges vendedor, forma de pago (Efectivo / Débito / Crédito / Transferencia), descuento a toda la venta y una nota opcional. En efectivo calcula el vuelto y aplica el redondeo a $10 de la Ley 20.956 (se puede desactivar).
- **Guardar**: queda con folio correlativo, fecha y hora. Puedes enviarla por WhatsApp, o configurar que WhatsApp se abra solo.
- **Precios**: escanea o busca y muestra el precio grande. Sirve como consultor de precios.
- **Ventas**: resumen del día (total, n° de ventas, ticket promedio, descuentos, por forma de pago y por vendedor). Puedes ver el detalle, reenviar por WhatsApp, repetir una venta, **anular** (no se borra, queda marcada), enviar el **cierre del día por WhatsApp** y **exportar a CSV** (se abre en Excel).
- **Lector físico**: si conectas una pistola lectora Bluetooth o USB, lee en el buscador (escribe el código + Enter).

## Actualizar precios

**Opción A, para todos los celulares:**
```
pip install openpyxl
python actualizar_listado.py InformeProductos.xlsx
```
Sube el `productos.json` nuevo al repositorio (Add file → Upload files, reemplaza el anterior). Cada celular toma los precios nuevos al abrir la página con internet.

**Opción B, solo un celular:** en Ajustes → *Actualizar desde Excel* eliges el InformeProductos.xlsx. El listado queda guardado solo en ese celular. Con *Volver al listado publicado* regresa al de la página.

Si modificas `index.html`, cambia `pos-lite-v1` por `pos-lite-v2` en `sw.js` para que los celulares carguen la versión nueva.

## Importante

- Las ventas se guardan **en el navegador de cada celular**. Si borras los datos del navegador o desinstalas la app, se pierden. El envío por WhatsApp sirve de registro central. Además, en Ajustes → *Descargar respaldo* obtienes un archivo que puedes restaurar.
- Los precios son los de la columna **P.Bruto** del informe.
- Esto es un registro interno de ventas. No emite boleta ni documento tributario.
