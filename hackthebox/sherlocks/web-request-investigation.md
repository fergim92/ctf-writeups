# Web request investigation

## Contexto

Investigacion estilo blue-team sobre requests HTTP sospechosos contra una aplicacion web.

## Preguntas guia

- Que IP genero mas errores HTTP?
- Que rutas fueron probadas?
- Hubo una respuesta `200` despues de multiples `404`?
- El user-agent corresponde a navegador real o automatizacion?

## Evidencia sintetica

| IP | Ruta | Estado | Interpretacion |
| --- | --- | --- | --- |
| `198.51.100.23` | `/.env` | 404 | Probe de archivo sensible |
| `198.51.100.23` | `/wp-admin` | 404 | Fingerprinting de CMS |
| `198.51.100.23` | `/server-status` | 403 | Probe de endpoint interno |

## Conclusion

La actividad parece reconocimiento automatizado. No hay evidencia de explotacion exitosa en el fragmento analizado, pero corresponde revisar logs posteriores, controles WAF y exposicion de rutas sensibles.

## Mejoras

- Alertar por varias rutas sensibles desde la misma IP.
- Registrar user-agent y request ID.
- Mantener deny rules para archivos dotfile y paneles no usados.
