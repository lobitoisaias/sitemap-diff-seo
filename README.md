# Sitemap Diff SEO

Compara dos copias locales de un sitemap antes y después de una migración, un cambio de plugin o un despliegue. Permite identificar páginas que conviene revisar. Una URL retirada del XML puede seguir publicada e indexada.

## Prueba rápida

Necesitas Python 3.8 o posterior. Abre una terminal en la carpeta del proyecto. En Windows usa:

    py sitemap_diff.py examples/antes.xml examples/despues.xml

En macOS o Linux sustituye py por python3. El ejemplo conserva la receta de encebollado, retira lomo-saltado y agrega adobo. El informe JSON contiene los totales de URLs únicas y las listas ordenadas de altas y bajas.

## En tu sitio

Guarda una copia del sitemap de entradas antes del cambio y otra después. Si WordPress muestra un índice con varios archivos, abre el mismo sitemap hijo en ambas versiones. Guarda los XML en tu equipo y pasa sus rutas como argumentos. Para guardar el informe usa:

    py sitemap_diff.py antes.xml despues.xml > cambios.json


## Alcance

Lee archivos XML urlset descomprimidos. Compara las URLs completas y distingue rutas con y sin barra final, parámetros, protocolo y dominio. Ignora duplicados, orden de entradas y lastmod. No visita las páginas ni comprueba su indexación. Compara cada par por separado si tu sitio tiene varios sitemaps. Si cambió la paginación, una URL puede haberse trasladado a otro archivo hijo.

## Automatización

Añade --fail-on-removed para usarlo en una comprobación de despliegue. Códigos de salida: 0 para ejecución correcta, 1 si se activa esa opción y hay bajas, 2 para errores de entrada. La opción permite tratar una baja prevista como una decisión editorial que revisar.

## Contribuir

Abre un issue con dos XML mínimos, resultado obtenido y resultado esperado. Usa dominios de ejemplo. Para proponer un cambio, abre un pull request e incluye una forma de reproducirlo. Una primera mejora posible es comparar carpetas completas cuando las entradas cambian de sitemap hijo.

Licencia MIT.
