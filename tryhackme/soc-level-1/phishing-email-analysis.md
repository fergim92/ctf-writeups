# Phishing email analysis

## Contexto

Ejercicio de analisis de correo sospechoso con foco en headers, remitente, enlaces e indicadores.

## Checklist

- Validar `From`, `Reply-To`, `Return-Path` y dominios.
- Revisar SPF, DKIM y DMARC.
- Expandir URLs en entorno seguro.
- Extraer IOCs y buscar coincidencias en proxy/DNS/EDR.
- Documentar usuarios afectados y acciones de contencion.

## Hallazgos sinteticos

| Indicador | Valor |
| --- | --- |
| Dominio | `login.example-lab.test` |
| URL | `https://login.example-lab.test/session/verify` |
| IP | `198.51.100.90` |

## Respuesta

1. Bloquear dominio e IP en controles perimetrales si no hay falso positivo.
2. Buscar accesos al dominio en logs proxy/DNS.
3. Resetear credenciales de usuarios que ingresaron datos.
4. Enviar comunicacion interna con recomendaciones.

## Nota

Los indicadores son de documentacion/laboratorio y no corresponden a una campana real.
