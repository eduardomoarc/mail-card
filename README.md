# mail-card

Firmas de correo HTML para Gmail y Outlook, con íconos y links clicables.

**Página:** https://eduardomoarc.github.io/mail-card/

## Uso

1. Abrí la página y elegí una opción (A–G).
2. Pulsá **Copiar firma**.
3. Pegá (Ctrl+V) en:
   - **Gmail:** ⚙️ → Ver toda la configuración → General → Firma → Crear nueva.
   - **Outlook web:** ⚙️ → Correo → Redactar y responder → Firma.
   - **Outlook escritorio:** Archivo → Opciones → Correo → Firmas.
4. Enviate un correo de prueba para verificar íconos y links.

## Opciones

| Opción | Estilo | Uso sugerido |
|---|---|---|
| A | Clásica, centrada | Tarjeta de presentación |
| B | Horizontal con barra degradada | Firma completa |
| C | Oscura | Firma llamativa |
| D | Compacta, solo texto en el stack | Respuestas en hilos |
| E | Horizontal compacta | Firma completa, menos alto |
| F | Como E, ubicación a la derecha | Firma completa, más baja |
| G | Como F, con letra más grande | Firma principal |

## Estructura

```
index.html      # las 7 firmas + botones de copiar
signature.html  # firma de solo texto, sin imágenes
icons/          # PNG 2x usados por las firmas
```

Cada firma es una tabla con estilos inline (lo único que Gmail y Outlook respetan).
Al copiar, las rutas de `icons/` se reemplazan por URLs absolutas de GitHub Pages
(constante `BASE` en `index.html`), porque los clientes de correo necesitan imágenes públicas.

## Notas

- Los íconos se sirven desde GitHub Pages (Settings → Pages → `main` / root). Si cambiás
  el nombre del repo o del usuario, actualizá `BASE` en `index.html` y volvé a copiar la firma.
- Outlook bloquea imágenes hasta que el destinatario las permite; mientras tanto se ve el texto `alt`.
- En Outlook escritorio los degradados se ven como azul sólido.
- Para cambiar un ícono, reemplazá el PNG con el mismo nombre; las firmas ya pegadas lo toman solas.

## Créditos

- Íconos de marca: [Simple Icons](https://simpleicons.org/) (CC0). Los logos son marcas de sus respectivos dueños.
- Íconos de contacto y AI: [Lucide](https://lucide.dev/) (ISC).
- Tux, por Larry Ewing (lewing@isc.tamu.edu), creado con The GIMP.

## Licencia

Código bajo [MIT](LICENSE). Los datos personales y los logos de terceros no están incluidos en la licencia.
