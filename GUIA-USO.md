# Guía de uso — Perfetto en OpenCode

Esta guía asume que ya ejecutaste `python install.py` (ver `README.md`).

## 1. Cómo funciona

`trace_processor` es un motor SQL sobre una traza. Cada traza es un archivo con
eventos (slices, hilos, procesos, contadores, llamadas al sistema, muestras de
CPU, volcados de memoria…). La skill enseña al agente a:

1. Cargar la traza una vez en una **sesión** en segundo plano.
2. Escribir **PerfettoSQL** contra esa sesión.
3. Reportar números medidos + la consulta que los produjo.

## 2. Preparar el PATH (una vez por sesión de terminal)

```powershell
$env:PATH = "$env:USERPROFILE\.config\opencode\bin;$env:PATH"
trace_processor --version
```

En OpenCode no necesitas esto: el agente usa la ruta absoluta del wrapper.

## 3. Consultas directas desde la terminal

### Pregunta rápida (re-parsea cada vez)

```powershell
trace_processor query C:\traces\startup.pftrace "SELECT ts, dur, name FROM slice WHERE dur > 5e8 LIMIT 5"
```

### Cargar una vez y consultar muchas (recomendado)

```powershell
trace_processor server unix --name mi_sesion --daemonize C:\traces\startup.pftrace
trace_processor query --remote mi_sesion "SELECT COUNT(*) FROM slice"
trace_processor query --remote mi_sesion -f consultas.sql
trace_processor server kill mi_sesion
```

La sesión conserva estado: `CREATE PERFETTO TABLE` o `INCLUDE PERFETTO MODULE`
hechos una vez siguen disponibles en la siguiente llamada.

## 4. Casos de uso típicos

| Pregunta | Módulo / tabla |
|---|---|
| Arranque de app Android | `INCLUDE PERFETTO MODULE android.startup.startups;` → `android_startups` |
| Frames y *jank* | `INCLUDE PERFETTO MODULE android.frames.timeline;` → `android_frames` |
| ANRs | `INCLUDE PERFETTO MODULE android.anrs;` → `android_anrs` |
| CPU por hilo/proceso | `INCLUDE PERFETTO MODULE sched.with_context;` → `sched_with_thread_process` |
| Memoria (RSS, LMK) | `INCLUDE PERFETTO MODULE linux.memory.process;` |
| Frecuencia de CPU | `INCLUDE PERFETTO MODULE linux.cpu.frequency;` |
| Muestreo de CPU (perfil) | `INCLUDE PERFETTO MODULE stacks.cpu_profiling;` |
| Memoria Java (heap graph) | workflow `workflows/android_memory/heap_dump.md` |
| GPU (ocupación, DVFS) | workflow `workflows/gpu/*` |

Antes de escribir SQL a mano, busca en la librería estándar:

```sql
SELECT qualified_name, object_type, short_description
FROM __intrinsic_stdlib_objects
WHERE exposed = 1 AND regexp('startup|launch', summary, 'i')
LIMIT 20;
```

## 5. Prompts que puedes usar en OpenCode

- «Analiza `C:\traces\startup.pftrace` y desglosa el arranque del hilo principal.»
- «¿Qué hilos consumieron más CPU en los primeros 2 segundos de `startup.pftrace`?»
- «¿Por qué hubo *jank* en `jank.pftrace`? ¿Qué hacía el hilo de UI?»
- «Investiga retención de objetos y posibles fugas en `heap_dump.pftrace`.»
- «Compara `before.pftrace` y `after.pftrace`: ¿creció la memoria?»
- «¿Esta carga de GPU está limitada por GPU o por el host? Traza: `game.pftrace`.»
- «Graba 10 s de `com.example.app` en el dispositivo Android conectado y dime qué tarda más.»

## 6. Grabar trazas

- **Android** (dispositivo conectado por ADB): ver
  `infra-references/recording_android_traces.md` dentro de la skill.
- **Linux** (host local): ver `infra-references/recording_linux_traces.md`.
- **Windows/macOS**: el proyecto no graba trazas de sistema; solo **analiza**
  trazas existentes (Chrome JSON, ftrace, macOS Instruments, etc.).

## 7. Exportar resultados

```powershell
trace_processor export sqlite -o trace.db C:\traces\startup.pftrace
trace_processor export arrow_tar -o tablas.tar C:\traces\startup.pftrace
trace_processor convert json C:\traces\startup.pftrace trace.json
```

## 8. Reglas de PerfettoSQL que el agente aplica

- Une por `utid`/`upid`, no por `tid`/`pid` (el SO los recicla).
- `dur = -1` significa «abierto al final de la traza»; usa
  `IIF(dur = -1, trace_end() - ts, dur)`.
- Usa `GLOB`/`regexp()` antes que `LIKE`.
- Agrega (`COUNT`, `SUM`, `GROUP BY`) en vez de volcar millones de filas.
- Materializa intermedios con `CREATE PERFETTO TABLE` para consultas caras.

## 9. Documentación

- Empezar con PerfettoSQL: <https://perfetto.dev/docs/analysis/perfetto-sql-getting-started>
- Referencia de `trace_processor`: <https://perfetto.dev/docs/reference/trace-processor-cli>
- Tablas predefinidas: <https://perfetto.dev/docs/analysis/sql-tables>
- Librería estándar: <https://perfetto.dev/docs/analysis/stdlib-docs>
- UI web (abre trazas sin instalar nada): <https://ui.perfetto.dev/>
