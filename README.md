# choose-model

Skill de Codex para seleccionar el modelo y nivel de razonamiento menos costosos que puedan completar una tarea de forma fiable.

El catálogo distingue entre descubrimiento, planificación, implementación, verificación y revisiones de alto riesgo. También conserva la fecha y las fuentes de cada revisión para evitar recomendaciones basadas en modelos desactualizados.

## Instalación

Copia la carpeta `choose-model` al directorio de skills de Codex:

```text
~/.codex/skills/choose-model
```

Después puede invocarse con `$choose-model` o seleccionarse automáticamente cuando se necesite elegir un modelo.

## Mantenimiento

La disponibilidad de la cuenta se comprueba contra el selector actual de Codex. Las capacidades se verifican únicamente con documentación oficial de OpenAI. El catálogo se revisa mensualmente o cuando un modelo recomendado deja de estar disponible.

## Licencia

MIT
