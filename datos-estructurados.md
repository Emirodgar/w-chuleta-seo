---
title: Datos estructurados (schema.org y JSON-LD) - Guía práctica para SEO
description: "Qué son los datos estructurados, cuáles siguen dando resultados enriquecidos en Google (Article, Breadcrumb, Organization, Product), las reglas de Google, ejemplos en JSON-LD y cómo validarlos."
date: 19/11/2026
folder: contenidos
author: Emirodgar
layout: default_1
permalink: datos-estructurados

---

Los **datos estructurados** son un código que describe el contenido de una página a los buscadores: que es un artículo, quién lo firma, cuándo se publicó o qué producto se vende. Esta guía explica qué hacen de verdad, qué tipos siguen siendo útiles en Google, las reglas que debes cumplir y cómo comprobarlos.
{:.lead}

<p><a class="btn js-nl-cta" data-cta="datos-estructurados" href="https://newsletter.chuletaseo.com/?utm_source=chuletaseo.com&amp;utm_medium=guia&amp;utm_campaign=datos-estructurados">Recibir la newsletter</a></p>

1. Índice
{:toc}

## Qué hacen los datos estructurados (y qué no)

Según la [documentación de Google](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data){:target="_blank"}, Google usa los datos estructurados para entender el contenido de una página y puede usarlos para mostrar resultados enriquecidos. El lenguaje es prudente: pueden hacer los resultados más atractivos, no lo garantizan.

Tres ideas que conviene tener claras:

- **No son un factor de posicionamiento directo.** Google indica que un problema de datos estructurados puede provocar una acción manual que quita la elegibilidad para resultados enriquecidos, pero que eso no afecta a cómo se posiciona la página.
- **Un marcado válido no garantiza nada.** Google puede elegir otro tipo de resultado y no garantiza que tus datos estructurados se muestren.
- **Ayudan a entender, también para la IA.** Una descripción clara de quién eres y de qué trata la página es útil. No tengo una fuente de Google que diga que los datos estructurados influyan en las respuestas de IA, así que no lo doy por demostrado.

## Formato: usa JSON-LD

Google admite **JSON-LD, Microdata y RDFa** y dice que los tres son igual de válidos si el marcado es correcto, pero recomienda JSON-LD. Es el más fácil de mantener: va en un bloque aparte y no se mezcla con el HTML visible.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Título del artículo",
  "datePublished": "2026-11-19T09:00:00+01:00",
  "dateModified": "2026-11-19T09:00:00+01:00",
  "author": [{
    "@type": "Person",
    "name": "Nombre del autor",
    "url": "https://tuweb.com/autor/nombre"
  }]
}
</script>
```

## Los tipos que merece la pena implementar

Google mantiene una [galería de funciones de búsqueda](https://developers.google.com/search/docs/appearance/structured-data/search-gallery){:target="_blank"} con unos 25 tipos. Estos son los que le sirven a la mayoría de los sitios:

| Tipo | Para qué sirve | Dónde ponerlo |
|---|---|---|
| **Organization** | Aclara quién eres: nombre, URL, logotipo y perfiles oficiales. | La home o una página "Quiénes somos". |
| **Article** | Describe artículos y entradas: título, fechas y autor. | Cada artículo. |
| **BreadcrumbList** | Muestra la ruta de navegación de la página. | Páginas con migas de pan. |
| **Product** | Datos de producto: precio, disponibilidad y valoraciones. | Fichas de producto. |
| **LocalBusiness** | Datos de un negocio local. | La página del negocio. |

### Organization

Según la [documentación de Google](https://developers.google.com/search/docs/appearance/structured-data/organization){:target="_blank"}, no hay propiedades obligatorias. Las recomendadas son `name`, `url`, `logo`, `sameAs` y `address`, entre otras. Va en la home o en una sola página que describa la organización, no hace falta en todas. Usa el subtipo más específico que te corresponda. El logotipo debe medir al menos 112x112 px, ser rastreable e indexable y verse bien sobre fondo blanco.

### Article

Google lo [documenta](https://developers.google.com/search/docs/appearance/structured-data/article){:target="_blank"} sin propiedades obligatorias, con estas recomendadas: `headline`, `image`, `datePublished`, `dateModified` y `author`. Las normas sobre autores:

- Incluye todos los autores que aparecen en la página, cada uno por separado.
- En `author.name` solo el nombre, sin cargos ni tratamientos.
- Añade `url` o `sameAs` con una URL válida, como la página de perfil.
- Pon la zona horaria en las fechas.

### BreadcrumbList

La [documentación](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb){:target="_blank"} pide al menos dos elementos con `position`, `name` e `item`. El último puede omitir `item`. Las migas deben representar un recorrido típico del usuario, no copiar la estructura de la URL.

### Product

Para [fragmentos de producto](https://developers.google.com/search/docs/appearance/structured-data/product-snippet){:target="_blank"} se exige `name` y al menos uno de `review`, `aggregateRating` u `offers`. Google distingue entre fichas donde se puede comprar (informe de fichas de comerciante) y otras páginas de producto, como reseñas.

Si tienes una tienda, mira el ejemplo completo y el resto de pasos en [SEO para compras con IA](https://chuletaseo.com/seo-compras-ia).

## Lo que ya no da resultados: FAQ y HowTo

- **FAQ:** la documentación de Google indica que el resultado enriquecido de preguntas frecuentes **dejó de mostrarse el 7 de mayo de 2026** y que la documentación se retiró el 15 de junio de 2026.
- **HowTo:** Google también retiró su documentación porque ese resultado enriquecido ya no se muestra.

No hace falta quitar el marcado que ya tengas: según lo que Google ha dicho en estos casos, dejarlo no causa problemas. Si estás pensando en añadirlo solo para ganar el desplegable en Google, ya no compensa. Mantenerlo puede seguir teniendo sentido si el contenido es una lista de preguntas visible para los lectores.

## Reglas de Google que no debes saltarte

Resumen de las [directrices generales](https://developers.google.com/search/docs/appearance/structured-data/sd-policies){:target="_blank"}:

- **Visible:** el marcado debe describir contenido que el usuario ve. No marques contenido oculto.
- **Verdadero:** debe representar fielmente la página. Etiquetar unas instrucciones como receta o una emisión como evento local es una infracción.
- **Honesto:** no uses el marcado para engañar ni para suplantar a personas u organizaciones. Las reseñas falsas pueden acarrear una acción manual.
- **Actualizado:** el contenido con fecha debe mantenerse vigente.
- **Completo:** incluye todas las propiedades obligatorias del tipo. Sin ellas, la página no es elegible. Cuantas más recomendadas, mejor calidad.
- **Específico:** usa el tipo y las propiedades de schema.org más concretos que apliquen.
- **Accesible:** no bloquees con robots.txt ni noindex las páginas con datos estructurados.
- **Duplicadas:** si hay páginas duplicadas, aplica el mismo marcado a todas.

## Varios tipos en la misma página

- Anida los elementos cuando se refieren al mismo elemento principal, como una receta con un vídeo.
- Usa bloques separados para elementos distintos, como un artículo y las migas de pan.
- Enlaza elementos relacionados con `@id`.
- Marca el tipo de contenido principal de la página.

## Cómo validarlos y vigilarlos

1. **Antes de publicar:** [Rich Results Test](https://search.google.com/test/rich-results){:target="_blank"}, que comprueba la elegibilidad para resultados enriquecidos.
2. **Sintaxis de schema.org:** [Schema Markup Validator](https://validator.schema.org/){:target="_blank"}, que valida cualquier tipo, también los que Google no usa.
3. **Después de publicar:** la inspección de URL de Search Console confirma que Google ha encontrado el marcado.
4. **Vigilancia:** los informes de resultados enriquecidos de Search Console, porque las plantillas o el servidor pueden romper el marcado sin que te des cuenta. Mira la [guía de Search Console](https://chuletaseo.com/google-search-console).
5. **Impacto:** compara el rendimiento de unas pocas páginas antes y después, filtrando por URL.

Si lo gestionas con Tag Manager, mira primero cómo funciona el [dataLayer](https://chuletaseo.com/datalayer-gtm-ga4).

## Checklist

- [ ] Organization en la home, con logotipo y perfiles oficiales.
- [ ] Article en cada artículo, con autor, fechas y zona horaria.
- [ ] BreadcrumbList si la web tiene migas de pan.
- [ ] Product en fichas de producto, si las tienes.
- [ ] Todo el marcado corresponde a contenido visible.
- [ ] Validado con el Rich Results Test y el Schema Markup Validator.
- [ ] Informes de resultados enriquecidos de Search Console revisados cada mes.
- [ ] No has añadido FAQPage solo para obtener un resultado que ya no existe.

<section id="cs_recursos"></section>

## Recursos

- [Introducción a los datos estructurados (Google)](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data){:target="_blank"}
- [Directrices generales de datos estructurados](https://developers.google.com/search/docs/appearance/structured-data/sd-policies){:target="_blank"}
- [Galería de funciones de búsqueda](https://developers.google.com/search/docs/appearance/structured-data/search-gallery){:target="_blank"}
- [Rich Results Test](https://search.google.com/test/rich-results){:target="_blank"}
- [Schema Markup Validator](https://validator.schema.org/){:target="_blank"}
- [Herramientas SEO](https://chuletaseo.com/herramientas-seo)
- [Google Search Console: guía](https://chuletaseo.com/google-search-console)
- [SEO local](https://chuletaseo.com/seo-local)

<section id="cs_pr"></section>

## Preguntas y respuestas

<div class="row">
          <div class="col-lg-12">
            <div class="accordion accordion-alterate arrow-right" id="popularTopics">
              <div class="card">
                <div class="card-header" id="heading1">
                  <h5 class="mb-0"> <a href="#" class="collapsed" data-toggle="collapse" data-target="#collapse1" aria-expanded="false" aria-controls="collapse1">¿Los datos estructurados mejoran mi posicionamiento?</a> </h5>
                </div>
                <div id="collapse1" class="collapse" aria-labelledby="heading1" data-parent="#popularTopics">
                  <div class="card-body">Según Google, un problema en los datos estructurados no afecta a cómo se posiciona la página en la búsqueda web. Lo que hacen es ayudar a entender el contenido y hacerlo elegible para resultados enriquecidos. Y ni siquiera un marcado válido garantiza que se muestren.</div>
                </div>
              </div>
              <div class="card">
                <div class="card-header" id="heading2">
                  <h5 class="mb-0"> <a href="#" class="collapsed" data-toggle="collapse" data-target="#collapse2" aria-expanded="false" aria-controls="collapse2">¿Qué formato debo usar?</a> </h5>
                </div>
                <div id="collapse2" class="collapse" aria-labelledby="heading2" data-parent="#popularTopics">
                  <div class="card-body">JSON-LD. Google admite JSON-LD, Microdata y RDFa y dice que los tres valen siempre que el marcado sea válido, pero recomienda JSON-LD.</div>
                </div>
              </div>
              <div class="card">
                <div class="card-header" id="heading3">
                  <h5 class="mb-0"> <a href="#" class="collapsed" data-toggle="collapse" data-target="#collapse3" aria-expanded="false" aria-controls="collapse3">¿Sigo teniendo que marcar las preguntas frecuentes con FAQPage?</a> </h5>
                </div>
                <div id="collapse3" class="collapse" aria-labelledby="heading3" data-parent="#popularTopics">
                  <div class="card-body">Para obtener el resultado enriquecido, ya no: Google indica que dejó de mostrarse el 7 de mayo de 2026 y retiró su documentación el 15 de junio de 2026. Dejar el marcado puesto no es un problema según lo que Google ha dicho sobre estos casos, aunque ya no aporta ese resultado.</div>
                </div>
              </div>
              <div class="card">
                <div class="card-header" id="heading4">
                  <h5 class="mb-0"> <a href="#" class="collapsed" data-toggle="collapse" data-target="#collapse4" aria-expanded="false" aria-controls="collapse4">¿Puedo marcar contenido que el usuario no ve?</a> </h5>
                </div>
                <div id="collapse4" class="collapse" aria-labelledby="heading4" data-parent="#popularTopics">
                  <div class="card-body">No. Google exige que el marcado describa contenido visible: no marques lo que no se muestra a los lectores de la página. Hacerlo puede acarrear una acción manual que quita la elegibilidad para resultados enriquecidos.</div>
                </div>
              </div>
              <div class="card">
                <div class="card-header" id="heading5">
                  <h5 class="mb-0"> <a href="#" class="collapsed" data-toggle="collapse" data-target="#collapse5" aria-expanded="false" aria-controls="collapse5">¿Qué herramientas uso para comprobarlo?</a> </h5>
                </div>
                <div id="collapse5" class="collapse" aria-labelledby="heading5" data-parent="#popularTopics">
                  <div class="card-body">El Rich Results Test para comprobar la elegibilidad antes de publicar, la inspección de URL para confirmar que Google ve el marcado, los informes de resultados enriquecidos de Search Console para vigilarlo, y el Schema Markup Validator para validar la sintaxis de schema.org.</div>
                </div>
              </div>
            </div>
          </div>
        </div>
