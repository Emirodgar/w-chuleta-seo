---
title: SEO para compras con IA - Cómo aparecer en ChatGPT y Google
description: "Cómo preparar tu tienda para que ChatGPT y Google recomienden tus productos: qué funciona ya en España, qué datos completar y cómo medir los resultados."
date: 01/01/2027
folder: contenidos
author: Emirodgar
layout: default_1
permalink: seo-compras-ia

---

Cada vez más gente pide a ChatGPT o a Google que le recomiende un producto. El asistente responde con unas pocas opciones, y si la tuya no está, es difícil que te consideren. Esta guía explica cómo eligen, **qué puedes usar ya desde España** y qué trabajo merece la pena en una tienda online.
{:.lead}

1. Índice
{:toc}

## Lo esencial en un minuto

- **El canal es pequeño, pero crece.** En 12.655 tiendas analizadas por Ahrefs, ChatGPT y AI Mode sumaban cerca del 1 % de las visitas y el 0,9 % de las compras.
- **Lo importante hoy es que te recomienden.** La compra dentro del asistente aún no está documentada para España.
- **Empieza por Merchant Center y tus fichas.** Sirven también para el buscador de siempre.
- **El feed de ChatGPT está pensado de momento para Estados Unidos.** Desde España, trabaja tu web y lo que otros dicen de ti.
- **No hay un ranking que medir.** Las respuestas cambian según la pregunta, la persona y el día.

## Qué funciona en España

Muchas guías en inglés dan por hecho que vendes en Estados Unidos. Esta es la situación a 1 de enero de 2027:

| Función | ¿En España? |
|---|---|
| Fichas gratuitas de Google (Merchant Center) | **Sí.** Google incluye a España en sus [requisitos de envío](https://support.google.com/merchants/answer/13889434?hl=en){:target="_blank"}. |
| Pago dentro de AI Mode y Gemini (UCP) | **No.** La ayuda de Google lo limita a [Estados Unidos, Canadá y Australia](https://support.google.com/merchants/answer/16837055?hl=en){:target="_blank"}, y a comercios seleccionados. |
| Informe de IA de Merchant Center | **No.** Anunciado para [cinco países](https://support.google.com/merchants/answer/17117204?hl=en){:target="_blank"}: Estados Unidos, Canadá, Australia, India y Nueva Zelanda. |
| Feed de productos en ChatGPT | **No de forma general.** La carga estándar [se dirige a Estados Unidos](https://developers.openai.com/commerce/specs/feed){:target="_blank"}; otros mercados necesitan que OpenAI los confirme. |
| Que ChatGPT lea y cite tu web | **Sí**, si permites el acceso a su rastreador. |

Si vendes también en alguno de esos países, revisa los requisitos de cada función. Cambian a menudo, así que comprueba la página oficial antes de invertir en una integración.

## Cómo eligen los productos

Ninguna plataforma publica su fórmula. OpenAI es la que más explica. Según su [página de ayuda](https://help.openai.com/en/articles/11128490-shopping-with-chatgpt-search){:target="_blank"}, ChatGPT tiene en cuenta:

- **Lo que pide la persona** y su contexto, incluida la memoria.
- **Los datos del producto:** precio, descripción y otra información de comercios y terceros.
- **Contenido de otras webs**, como las reseñas.
- **Lo que el modelo ya sabía** antes de buscar.

Después decide qué tiendas enseña. Ahí menciona la disponibilidad, el precio, la calidad y si eres el fabricante o el vendedor principal. OpenAI aclara que estos resultados **no son anuncios**.

En Google, las respuestas con IA pueden incluir fichas de producto. Su [guía de optimización](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide?hl=es){:target="_blank"} recomienda Merchant Center para ganar visibilidad en ellas y dice que no necesitas `llms.txt` ni un marcado especial.

### Qué se repite en las respuestas

[Ahrefs](https://ahrefs.com/blog/ai-shopping/){:target="_blank"} analizó preguntas del tipo «el mejor X» en seis asistentes, con datos sobre todo de Estados Unidos:

- La respuesta habitual recomienda **entre tres y seis productos**.
- El 86 % de las recomendaciones cita **características** y el 71 % explica **para quién es** el producto. El precio aparece en cerca de la mitad.
- Los seis asistentes pusieron la misma marca en primer lugar **solo el 11 % de las veces**.

Estas razones son las que el asistente escribe, no necesariamente las que usa para decidir. Aun así, te dicen qué información necesita encontrar. Ten en cuenta también que Ahrefs vende una herramienta para medir esto.

## Qué hacer, por orden

### 1. Comprueba que pueden leer tus fichas

- Permite `Googlebot`, `Bingbot` y `OAI-SearchBot`. Puedes bloquear `GPTBot`, que se usa para entrenar, sin salir de la búsqueda de ChatGPT. Tienes las reglas en la guía de [rastreadores de IA](https://chuletaseo.com/rastreadores-ia-robots-txt).
- Mira también el **CDN y el firewall**. Pueden bloquear un rastreador aunque `robots.txt` lo permita.
- Pon el precio, el stock y las características **en el HTML inicial**. Algunos rastreadores de IA no ejecutan JavaScript.

Para probarlo, abre una ficha con JavaScript desactivado. Si desaparece el precio, ellos tampoco lo ven.

### 2. Envía tu catálogo a Merchant Center

Activa las **fichas gratuitas** y rellena también los atributos opcionales: material, talla, color, compatibilidad, edad recomendada. Son los detalles que la gente añade al preguntar: «impermeable», «para un piso pequeño», «por menos de 100 €».

No es obligatorio para salir en los resultados de Google, pero sí para la pestaña Shopping, y te da más control sobre precios y stock que esperar al rastreo.

Si usas Shopify, tu catálogo ya está [integrado con ChatGPT](https://help.openai.com/en/articles/11128490-shopping-with-chatgpt-search){:target="_blank"} sin que hagas nada. Eso no garantiza que aparezcas ni amplía los países disponibles.

### 3. Marca cada ficha con datos estructurados

Google exige `name`, `image` y `offers` para las [fichas de comerciante](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing?hl=en){:target="_blank"}. Añade la marca y el código GTIN si el producto lo tiene:

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Mochila urbana impermeable de 20 litros",
  "image": "https://www.ejemplo.com/fotos/mochila-20l.jpg",
  "description": "Mochila impermeable para portátiles de hasta 14 pulgadas.",
  "brand": { "@type": "Brand", "name": "Marca Ejemplo" },
  "sku": "MOCH-20-NEGRO",
  "gtin13": "8412345678905",
  "offers": {
    "@type": "Offer",
    "url": "https://www.ejemplo.com/mochila-20l",
    "price": "59.90",
    "priceCurrency": "EUR",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition"
  }
}
```

No inventes un GTIN ni pongas ahí tu referencia interna. El precio y el stock deben coincidir con los que ve el cliente. Más detalles en la guía de [datos estructurados](https://chuletaseo.com/datos-estructurados).

### 4. Escribe para la situación del cliente

La gente no pregunta por tu referencia. Pregunta «qué mochila me sirve para ir en moto con un portátil de 14 pulgadas». La ficha debería responder:

- **Para quién es**, y para quién no.
- **Qué límites tiene:** peso, medidas, compatibilidad.
- **En qué se diferencia** de las alternativas evidentes.
- **Dudas prácticas:** tallas, cuidados, envío y devoluciones.

| Antes | Después |
|---|---|
| «Mochila de alta calidad, perfecta para tu día a día.» | «Mochila de 20 litros para portátiles de hasta 14 pulgadas. Aguanta la lluvia, pero no es sumergible. Si llevas uno de 16, elige la de 28 litros.» |

### 5. Consigue que otros hablen del producto

Mientras el cliente compara, los asistentes citan sobre todo a medios y a quienes publican reseñas. Cuando ya sabe qué quiere, ganan peso las tiendas y las marcas.

1. Haz a varios asistentes las preguntas de tus clientes.
2. Apunta **qué páginas citan**.
3. Ofrece a esas páginas algo útil: producto para probar, datos propios o una corrección.
4. Pide reseñas a tus clientes de forma constante. No las compres ni las inventes.

No dependas de una sola fuente. Según Ahrefs, las citas de Reddit en ChatGPT cayeron un 88 % entre marzo y septiembre de 2026.

### 6. Mantén el mismo precio en todas partes

Actualiza a la vez la ficha, el feed, los datos estructurados y los marketplaces. OpenAI avisa de que los cambios de precio pueden tardar en reflejarse. Cuando acabe una oferta, retírala de todos los sitios.

### 7. Completa las páginas de envíos, devoluciones y garantía

Quien compra con un asistente puede pedirle: «solo si se puede devolver». Si tu web no lo aclara, el asistente no tiene qué responder.

[Metehan Yeşilyurt](https://metehan.ai/blog/ai-agents-read-policy-pages/){:target="_blank"} analizó las tiendas que mide Peec AI entre agosto y diciembre de 2026. Estas páginas recibían el **0,97 % de las peticiones de agentes** que actuaban por encargo de una persona, frente al 0,11 % de los rastreadores. Es una parte pequeña, y el estudio no mide si mejorarlas aumenta las ventas. Además, Peec AI vende una herramienta para medir este tráfico.

Aun así, es un arreglo barato que también ayuda a quien compra sin IA. Revisa si tu web responde a esto:

- **Devoluciones:** cuántos días hay y desde cuándo cuentan, quién paga el envío y qué pasa con cupones, lotes y regalos.
- **Envíos:** países, plazos, costes y qué ocurre si el paquete llega tarde o dañado.
- **Garantía:** qué cubre, cuánto dura y quién la gestiona, la tienda o la marca.

Saca las preguntas de los correos que ya recibe tu equipo de atención al cliente. Publica las respuestas como texto, no dentro de una imagen, y revisa las condiciones con quien lleve la parte legal.

## Campañas: prepáralas antes

Para Black Friday o Navidad no basta con publicar la semana anterior. iPullRank siguió 416 preguntas de compra durante casi dos años. En la semana del Black Friday de 2025, las listas de «los mejores» pasaron **del 46 % al 65 % de los enlaces** en las respuestas sobre juguetes, mientras las webs de las marcas no ganaron, según el [resumen de PPC Land](https://ppc.land/best-of-lists-climb-to-65-of-ai-black-friday-toy-links-ipullrank-finds/){:target="_blank"}.

Por eso conviene contactar con quienes hacen esas listas con tiempo. [Semrush](https://www.semrush.com/blog/holiday-ecommerce-seo-for-ai-search/){:target="_blank"} recomienda empezar en agosto o septiembre.

## Cómo medirlo

| Qué quieres saber | Dónde mirarlo |
|---|---|
| Clics desde AI Overviews y AI Mode | [Informe de IA de Search Console](https://chuletaseo.com/informe-ia-search-console), filtrando tus fichas |
| Visitas y ventas desde ChatGPT y otros | [GA4](https://chuletaseo.com/medir-trafico-ia-ga4) |
| Si te recomiendan | Preguntas repetidas en cada asistente |
| Ventas que empezaron en una IA | Una pregunta al comprar: «¿Cómo nos conociste?» |

Para saber **si te recomiendan**, prepara entre 10 y 20 preguntas reales y repítelas varias veces, en días distintos. Anota en qué porcentaje apareces, no en qué posición. Una sola consulta no demuestra nada.

Las visitas que veas en GA4 son **un mínimo**. Parte llega sin referencia y se cuenta como tráfico directo, y quien te descubre en ChatGPT y luego busca tu marca aparece como una visita de Google.

## Lista de comprobación

- [ ] Los rastreadores de búsqueda acceden a las fichas.
- [ ] Precio, stock y características se ven sin JavaScript.
- [ ] Merchant Center tiene las fichas gratuitas activas y sin errores.
- [ ] Los atributos opcionales están completos en los productos principales.
- [ ] Los datos estructurados coinciden con la ficha.
- [ ] Cada ficha dice para quién es el producto y para quién no.
- [ ] Envíos, devoluciones y garantía resuelven también los casos especiales.
- [ ] Hay una lista de preguntas para revisar cada mes.

## Errores frecuentes

- **Empezar por el pago con agentes.** Primero tienen que recomendarte, y en España aún no está disponible en Google.
- **Crear un `llms.txt` para vender más.** Google dice que no lo necesitas.
- **Copiar la descripción del fabricante.** No aporta nada que no tengan las demás tiendas.
- **Mirar una respuesta y sacar conclusiones.** Cambian de un día para otro.
- **Fiarse de las cifras de Estados Unidos.** Sirven para orientarte, no como previsión para tu tienda.

<section id="cs_recursos"></section>

## Recursos

- `Inglés` - [Cómo elige ChatGPT los productos (ayuda de OpenAI)](https://help.openai.com/en/articles/11128490-shopping-with-chatgpt-search){:target="_blank"}
- `Inglés` - [Fichas gratuitas de productos (Merchant Center)](https://support.google.com/merchants/answer/13889434?hl=en){:target="_blank"}
- `Inglés` - [Compartir los datos de tus productos con Google](https://developers.google.com/search/docs/specialty/ecommerce/share-your-product-data-with-google?hl=en){:target="_blank"}
- `Inglés` - [Estudio de Ahrefs sobre compras con IA](https://ahrefs.com/blog/ai-shopping/){:target="_blank"}
- [Búsqueda con IA: lo vigente hoy](https://chuletaseo.com/busqueda-ia)
- [SEO e inteligencia artificial](https://chuletaseo.com/seo-inteligencia-artificial)

<section id="cs_pr"></section>

## Preguntas y respuestas

### ¿Puedo vender directamente dentro de ChatGPT desde España?

No cuentes con ello por ahora. OpenAI explica que, por defecto, el cliente termina la compra en tu web o en tu aplicación, y su feed estándar se dirige a Estados Unidos.

### ¿Tengo que pagar para que ChatGPT me recomiende?

No. OpenAI separa los anuncios de los resultados de producto.

### ¿Merchant Center es obligatorio para salir en las respuestas de Google?

No, pero Google lo recomienda porque le ayuda a entender tus productos. Para la pestaña Shopping sí es imprescindible.

### ¿Merece la pena para una tienda pequeña?

Sí, si empiezas por lo que también mejora tu SEO: fichas completas, datos correctos y reseñas. Deja las integraciones para cuando estén disponibles en tu mercado.
