# CTF writeups y laboratorios SOC

Repositorio de writeups defensivos para salas y laboratorios tipo TryHackMe/HTB, enfocado en analisis de logs, SIEM, respuesta a incidentes y documentacion tecnica.

## Contenido

- `tryhackme/soc-level-1/`: notas de ruta SOC Level 1.
- `hackthebox/sherlocks/`: investigaciones estilo blue-team.
- `tools/ioc_extract.py`: extractor simple de IOCs para apoyar writeups.
- `templates/writeup-template.md`: formato repetible para nuevos casos.

## Politica de publicacion

- No se publican flags reales.
- No se incluyen credenciales ni material de terceros.
- Los indicadores incluidos son sinteticos o reservados para documentacion.
- El foco esta en razonamiento, evidencias y lecciones defensivas.

## Validacion

```bash
python -m unittest discover -s tests
python tools/ioc_extract.py data/samples/soc-log-excerpt.txt --format md
```
