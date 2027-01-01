---
title: Informe de IA en Search Console - Cómo leerlo sin equivocarte
description: "Cómo leer el informe de IA de Search Console: qué miden los clics y el CTR de AI Overviews y AI Mode, qué puedes comparar y qué decisiones tomar."
date: 01/01/2027
folder: informes
author: Emirodgar
layout: default_1
permalink: informe-ia-search-console

---

Search Console ya te dice cuántos clics recibes desde **AI Overviews y AI Mode**. El dato es útil, pero es fácil leerlo mal: no se suma al informe general, mezcla dos funciones distintas y no enseña las consultas. Esta guía explica qué mide, qué puedes comparar y qué hacer con ello.
{:.lead}

1. Índice
{:toc}

## Lo esencial en un minuto

- **Está en** *Rendimiento → Resultados de búsqueda → IA generativa*. Discover tiene su propio informe.
- **Muestra** clics, impresiones y CTR por página, país, dispositivo y fecha.
- **No muestra** la posición media ni las consultas una a una.
- **No sumes sus clics a los del informe general:** ya están incluidos.
- **Hay datos desde el 18 de mayo de 2026**, así que todavía no puedes comparar con el año anterior.

## Qué incluye y qué no

Según la [ayuda de Google](https://support.google.com/webmasters/answer/16984139?hl=en){:target="_blank"}:

| Incluido | Fuera del informe |
|---|---|
| AI Overviews | La app de Gemini y otros productos de Google |
| AI Mode | Los experimentos de Search Labs |
| Búsquedas de texto y multimodales (Lens, Rodear para buscar, imágenes subidas) | ChatGPT, Perplexity, Copilot y demás asistentes |

AI Overviews y AI Mode **aparecen juntos**: el informe no permite separarlos. Para las visitas desde otros asistentes, usa la guía para [medir el tráfico de IA en GA4](https://chuletaseo.com/medir-trafico-ia-ga4).

### Si no ves el informe

Hay dos motivos habituales:

1. **Tu sitio aún no tiene suficientes impresiones** en estas funciones.
2. **Está excluido de ellas.** Compruébalo en *Ajustes → Search generative AI*. Lo explico en la guía de [rastreadores de IA](https://chuletaseo.com/rastreadores-ia-robots-txt).

## Qué significa cada métrica

- **Clic:** alguien pulsa un enlace a tu web desde la respuesta de IA.
- **Impresión:** se muestra un enlace a tu web en la respuesta. En un evento en Zúrich, Google explicó que el enlace [debe estar visible por defecto](https://useo.es/clics-ia-search-console/){:target="_blank"}: si hay que desplegar una sección para verlo, no cuenta hasta que se abre.
- **CTR:** clics divididos entre impresiones.

Dos reglas de Google que cambian la lectura:

- **Cada pregunta de seguimiento en AI Mode [cuenta como una consulta nueva](https://support.google.com/webmasters/answer/7042828?hl=en){:target="_blank"}.** Una sola conversación puede darte varias impresiones.
- **El gráfico y la tabla no suman igual.** Si una respuesta enlaza tres páginas tuyas, verás una impresión en el gráfico y tres en la tabla de páginas. Que los totales no coincidan es normal.

Una impresión indica que apareció un enlace. No indica que la respuesta nombre tu marca ni que alguien leyera el enlace.

## Cómo calcular cuánto pesa la IA en tu tráfico

Los clics de IA ya forman parte del informe general. Lo aclaró Google en ese mismo evento de Zúrich y lo confirma el [análisis de Kevin Indig en Growth Memo](https://www.growth-memo.com/p/everything-we-ever-wanted-to-know){:target="_blank"}. Por eso se divide, no se suma:

```
Peso de la IA = clics del informe de IA / clics del informe general
```

Ejemplo inventado: con 1.000 clics en el informe general y 100 en el de IA, la IA aporta el 10 % de tus clics de búsqueda. No tienes 1.100 clics.

Para que la cuenta salga bien:

1. **Usa las mismas fechas y el mismo tipo de búsqueda** en los dos informes.
2. **Toma los totales del gráfico** en ambos. No mezcles el gráfico de uno con la tabla del otro.
3. **Hazlo para todo el sitio, sin filtrar por país o dispositivo.** Al cruzar páginas con esos filtros, Indig encontró más clics o impresiones de IA que totales en el 71 % de las filas, algo imposible. Sin filtro de país ocurría en el 0,3 %. No se conoce la causa.

También puedes restar los clics de IA a los generales para estimar los clics sin IA. Con las impresiones es menos fiable, porque un resultado normal y un enlace de IA en la misma búsqueda pueden contar como una sola impresión en el informe general.

## ¿Mi CTR es bueno o malo?

No hay una cifra de referencia válida para todos. Estos son los datos publicados hasta ahora, con muestras pequeñas y sitios muy distintos:

| Fuente | Muestra | Resultado |
|---|---|---|
| [useo](https://useo.es/clics-ia-search-console/){:target="_blank"} | Unas 60 propiedades, 3 meses | La mayoría, entre el 1 % y el 4 %. Un par, cerca del 7 %. |
| [Growth Memo](https://www.growth-memo.com/p/everything-we-ever-wanted-to-know){:target="_blank"} | 9 sitios, desde mayo | Un 17 % menos de clics por enlace que en los resultados normales. Sin contar las portadas, un 24 % más. |
| [Marie Haynes](https://www.mariehaynes.com/gsc-generative-ai-reports/){:target="_blank"} | Su propia web, 3 meses | 0,89 % en IA y 0,68 % en la búsqueda web. |

Google afirma que la mitad de las propiedades con impresiones diarias en IA tienen mejor CTR en estas funciones que en la búsqueda general. Eso también significa que la otra mitad no, como [señala Esteve Castells](https://seopatia.estevecastells.com/p/seopatia-111-search-console-ya-cuenta-clics){:target="_blank"}.

**Las búsquedas de marca distorsionan la comparación.** Quien busca tu marca suele hacer clic en la portada, y eso sube el CTR del informe general. Compara primero páginas del mismo tipo: guías con guías y fichas con fichas.

### Más clics de IA no significa más tráfico

En los 9 sitios de Growth Memo, los clics de IA crecieron un 6,8 % entre mayo y diciembre, pero los clics normales estimados bajaron un 16,7 %. El total cayó un 14,6 %. Mira siempre las dos cifras juntas antes de presentar el crecimiento de la IA como una buena noticia.

## Qué hacer con los datos

Google da [consejos de uso](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide?hl=es){:target="_blank"} en su guía de optimización. Los combino con lo que ha funcionado en los análisis anteriores.

### 1. Ordena tus páginas en cuatro grupos

Abre la pestaña *Páginas* y compara cada una con la media de tu sitio. Descarta las que tengan pocas impresiones: Marie Haynes usa un mínimo de 200.

| | CTR alto | CTR bajo |
|---|---|---|
| **Muchas impresiones** | Tus modelos. Estudia qué ofrecen que la respuesta no resuelve. | La IA te usa como fuente, pero no genera visitas. Revísalas primero. |
| **Pocas impresiones** | Interesan a quien las ve. Refuerza el tema y su enlazado interno. | No les dediques tiempo todavía. |

### 2. Investiga las que tienen muchas impresiones y pocos clics

El informe no da consultas, pero puedes deducirlas con este método de [useo](https://useo.es/clics-ia-search-console/){:target="_blank"}:

1. Abre el informe general y filtra por esa página.
2. Busca las consultas con un CTR especialmente bajo.
3. Haz esas búsquedas en Google y mira si sale una respuesta de IA y cómo aparece tu enlace.

En uno de sus casos, el enlace salía con una imagen que no tenía relación con la página. Ahí el problema no era el texto.

### 3. Añade algo que la respuesta no pueda resumir

En la web de Marie Haynes, una página que define un concepto tuvo un CTR del 0,5 % y su guía práctica sobre el mismo tema, del 2,7 %. Es un solo sitio, pero encaja con lo que recomienda Google: contenido propio que vaya más allá de lo que ya sabe todo el mundo. Por ejemplo, datos tuyos, procesos paso a paso, herramientas o una opinión con experiencia detrás.

### 4. Separa lo estable de lo pasajero

Compara dos periodos iguales y fíjate en qué páginas mantienen los clics y cuáles suben y se apagan. Los últimos días pueden ser provisionales: el gráfico los marca con una línea de puntos.

### 5. Mira el negocio, no solo el clic

Search Console no sabe si la visita compró o dejó sus datos. GA4 tampoco separa los clics de AI Overviews y AI Mode. Lo que sí puedes hacer es seguir en GA4 las conversiones orgánicas de las páginas que más clics reciben desde la IA.

## Los temas y la cuota de impresiones

Google [anunció el 1 de diciembre de 2026](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights){:target="_blank"} una tarjeta nueva en el informe Insights. Agrupa consultas parecidas y muestra dos datos por grupo:

- **Impresiones** de tu sitio en respuestas de IA.
- **Cuota de impresiones:** en qué porcentaje de las respuestas de ese grupo hay al menos un enlace a tu web. Se da en cinco tramos (0-20 %, 20-40 %...) y solo en grupos con más de 100 impresiones.

No incluye clics por grupo y **se está desplegando de forma gradual**, así que puede que aún no la veas. Cuando la tengas, empieza por los temas importantes para tu negocio en los que tu cuota sea baja: revisa si tu contenido está al día o si falta una página que responda a esa necesidad.

## Sacar los datos por la API

Los mismos datos están en la [API de Search Console](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms){:target="_blank"} desde el 9 de diciembre de 2026, añadiendo `scope` a la petición de siempre:

```json
{
  "startDate": "2026-11-01",
  "endDate": "2026-11-30",
  "type": "web",
  "scope": "generativeAi",
  "dimensions": ["page"],
  "rowLimit": 1000
}
```

Repite la petición sin `scope` para obtener el total y calcular el peso de la IA. La tabla de la interfaz tiene el límite habitual de 1.000 filas.

## Rutina mensual

- [ ] Peso de la IA en tus clics, frente al mes anterior.
- [ ] Clics de IA y clics sin IA en la misma gráfica.
- [ ] Las diez páginas con más impresiones y CTR por debajo de tu media.
- [ ] Páginas que han ganado o perdido clics de IA.
- [ ] Cuota de impresiones de tus temas principales, si ya la tienes.
- [ ] Fechas de las [actualizaciones de Google](https://chuletaseo.com/actualizacion-core) del periodo.

## Errores frecuentes

- **Sumar los dos informes.** Cuentas los clics de IA dos veces.
- **Leer el CTR general como «CTR sin IA».** También incluye la IA.
- **Comparar tu portada con una guía.** La marca lo distorsiona todo.
- **Excluirte de la IA por un CTR bajo.** Dejarías de recibir también esos clics. Calcula antes cuántos son.
- **Comparar con las citas de Bing.** Bing Webmaster Tools incluye Copilot en otras aplicaciones, no solo el buscador.

<section id="cs_recursos"></section>

## Recursos

- `Inglés` - [Informe de rendimiento en IA generativa (ayuda de Google)](https://support.google.com/webmasters/answer/16984139?hl=en){:target="_blank"}
- `Inglés` - [Qué son las impresiones, la posición y los clics](https://support.google.com/webmasters/answer/7042828?hl=en){:target="_blank"}
- `Inglés` - [Control de IA generativa en Search Console](https://support.google.com/webmasters/answer/16908024?hl=en){:target="_blank"}
- [Estudio de useo sobre clics de IA en Search Console](https://useo.es/clics-ia-search-console/){:target="_blank"}
- `Inglés` - [Análisis de 9 sitios de Growth Memo](https://www.growth-memo.com/p/everything-we-ever-wanted-to-know){:target="_blank"}
- [Google Search Console: guía](https://chuletaseo.com/google-search-console)
- [Búsqueda con IA: lo vigente hoy](https://chuletaseo.com/busqueda-ia)

<section id="cs_pr"></section>

## Preguntas y respuestas

### ¿Puedo ver los clics de AI Mode por separado?

No. El informe junta AI Overviews y AI Mode, y tampoco los separa en la API.

### ¿Por qué tengo muchas impresiones y casi ningún clic?

Suele pasar con páginas que la IA usa para responder dudas sencillas: la respuesta ya resuelve la pregunta. Comprueba si esas páginas ofrecen algo más que una definición.

### ¿Por qué no coincide con GA4?

GA4 cuenta los clics de AI Overviews y AI Mode como búsqueda orgánica y no los distingue. Además, solo registra a quien acepta las cookies o no bloquea la medición, según cómo la tengas configurada.

### ¿La IA de Google envía más visitas que ChatGPT?

En el estudio de useo, sí en 38 de 40 propiedades, tras ajustar los datos de GA4. Compara las dos cifras en tu caso: el canal AI Assistant de GA4 y el informe de IA de Search Console.
