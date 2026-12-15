# Portafolio · Nicole Giannotti

Web personal de Nicole Giannotti (Content & Digital Marketing). Bilingüe ES/EN.

## Qué hay en cada carpeta

| Carpeta | Qué es |
|---|---|
| `site/` | **La web publicada.** Es lo único que despliega Cloudflare. |
| `site/cv/` | Los CV en PDF que se descargan desde la web. |
| `cv/` | Script que genera los CV (`mkcv.py`). |
| `weroad/` | Script y gráficos del proyecto WeRoad. |

## Publicar en Cloudflare Pages (gratis)

1. En Cloudflare: **Workers & Pages → Create → Pages → Connect to Git**.
2. Elige este repositorio de GitHub.
3. Configuración de compilación:
   - Framework preset: **None**
   - Build command: *(vacío)*
   - Build output directory: **`site`**
4. Nombre del proyecto: `nicolegiannotti` → la web queda en `https://nicolegiannotti.pages.dev`.

Cada vez que se suba un cambio a GitHub, Cloudflare vuelve a publicar la web solo.

## Cuando compres el dominio

1. En el proyecto de Pages: **Custom domains → Set up a domain** y escribe tu dominio.
2. Cambia `https://nicolegiannotti.pages.dev` por tu dominio en estos tres archivos:
   - `site/index.html` (línea `rel="canonical"`)
   - `site/robots.txt`
   - `site/sitemap.xml`
3. Da de alta el dominio en Google Search Console y envía `sitemap.xml`.

## Actualizar los CV

```bash
python3 cv/mkcv.py cv
```

Luego imprime `cv/cv_es.html` y `cv/cv_en.html` a PDF y cópialos en `site/cv/`.
