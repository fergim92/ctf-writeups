# SSH brute force triage

## Contexto

Laboratorio de ruta SOC Level 1 orientado a reconocer fuerza bruta SSH y validar si hubo acceso exitoso.

## Objetivo defensivo

Determinar si multiples fallos de autenticacion derivaron en compromiso de cuenta.

## Evidencia

| Fuente | Hallazgo |
| --- | --- |
| `auth.log` | Fallos repetidos para usuarios `root`, `admin`, `deploy` |
| SIEM | Correlacion por `srcip` en ventana de 5 minutos |
| Linux host | Login exitoso posterior para usuario de servicio |

## Analisis

1. Se agruparon eventos por IP origen y usuario.
2. Se busco un `Accepted password` posterior a los fallos.
3. Se comparo el origen con allowlists de VPN/monitoreo.
4. Se reviso si hubo comandos privilegiados o cambios de persistencia.

## Resultado

El caso se clasifica como sospechoso hasta validar con el dueno de la cuenta. La accion recomendada es rotar credenciales, bloquear temporalmente el origen y preservar logs.

## Lecciones

- La alerta de fuerza bruta debe enriquecerse con logins exitosos posteriores.
- El triaje L1 necesita ventana temporal clara y criterio de escalamiento.
- La documentacion debe separar evidencia observada de inferencias.
