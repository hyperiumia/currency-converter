# ADR-001: API de tasas de cambio con fallback

**Estado:** Aceptada
**Fecha:** 2026-05-24
**Proyecto:** currency-converter

## Contexto

El conversor necesita tasas de cambio actualizadas. Existen varias APIs gratuitas. Necesitamos una que sea confiable, sin API key, y con fallback.

## Opciones Consideradas

### Opcion A: exchangerate-api.com
- **Pros:** Sin API key, 1500 requests/mes gratis, JSON limpio, confiable
- **Contras:** Limite de requests en plan gratuito

### Opcion B: open.er-api.com
- **Pros:** Sin API key, sin limite de requests, datos actualizados
- **Contras:** Menos documentado, puede ser menos estable

### Opcion C: Frankfurter (frankfurter.app)
- **Pros:** Basado en BCE, sin API key, datos oficiales
- **Contras:** Solo monedas del BCE (~33), no incluye CLP, COP, etc.

## Decision

Usamos exchangerate-api.com como primaria y open.er-api.com como fallback. Ademas implementamos cache local de 1 hora para reducir llamadas a la API.

## Consecuencias

**Positivas:**
- Alta disponibilidad (dos APIs + cache)
- Sin necesidad de API key
- Soporte para 150+ monedas incluyendo Latinoamerica

**Negativas:**
- Datos no son en tiempo real (actualizacion diaria)
- Cache de 1 hora puede tener datos levemente desactualizados
