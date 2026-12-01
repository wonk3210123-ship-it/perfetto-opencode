# Perfetto para OpenCode

Kit de integración que instala la **skill oficial de Perfetto** (Google) en
[OpenCode](https://opencode.ai), para que el agente pueda analizar y grabar
**trazas de rendimiento** y responder preguntas de optimización con datos reales.

- Repositorio upstream: <https://github.com/google/perfetto>
- Documentación oficial: <https://perfetto.dev/docs/>
- Skill oficial para agentes: <https://perfetto.dev/docs/getting-started/using-ai>
- Licencia del upstream: **Apache-2.0**

> Este repo **no** es un fork de los ~300 MB del código de Perfetto. Es un
> instalador ligero que descarga únicamente la carpeta de la skill (~53 archivos
> de texto + un wrapper). El binario nativo (`trace_processor_shell.exe`, ~16 MB)
> se descarga y cachea solo en el primer uso.

## ¿Para qué sirve?

Con la skill instalada, en OpenCode puedes pedir en lenguaje natural cosas como:

- «Analiza `startup.pftrace` y dime por qué tarda el arranque de la app.»
- «¿Qué frames fueron *janky* en `jank.pftrace` y qué hacía el hilo de UI?»
- «Investiga fugas de memoria en `heap_dump.pftrace`.»
- «¿Esta carga de GPU está limitada por GPU o por el host?»
- «Graba 10 s de traza de `com.example.app` en el dispositivo conectado y dime qué tarda más.»

El agente carga la traza en `trace_processor`, escribe **PerfettoSQL** y te
devuelve números, la consulta usada y (si hace falta) un informe en Markdown.

## Requisitos

| Requisito | Notas |
|---|---|
| **Python 3** | Lo usa el wrapper `trace_processor` para bajar el binario. En Windows: `python --version`. |
| **curl** | Ya viene en Windows 10/11 (`curl.exe`). |
| **OpenCode** | La skill se instala en `~/.config/opencode/skills`. |
| **Git** (opcional) | Solo si quieres clonar/versionar este repo. |

La **grabación** de trazas de sistema requiere **Android** o **Linux**. En
Windows/macOS no se graban trazas de sistema; sí se pueden **analizar** trazas
ya existentes.

## Instalación

### Opción A — instalador ligero (recomendado, ~1 MB)

```powershell
git clone https://github.com/wonk3210123-ship-it/perfetto-opencode.git
cd perfetto-opencode
python install.py
```

Instala en `~/.config/opencode/skills/perfetto` y deja el wrapper en
`~/.config/opencode/bin/trace_processor`.

### Opción B — instalador oficial de Perfetto (descarga el tarball completo)

```powershell
curl.exe -fsSL https://get.perfetto.dev/agents-install | python - --agent opencode --yes
```

Mismo destino, pero descarga el repo entero (~300 MB) para copiar la skill.

### Verificar

```powershell
python "$env:USERPROFILE\.config\opencode\bin\trace_processor" --version
# → Perfetto vXX.X-...
```

En OpenCode, la skill aparece automáticamente como **`perfetto`**. Si no la ves,
ejecuta `/reload`.

## Uso en OpenCode

No hace falta invocarla a mano: menciona un archivo de traza (`.pftrace`,
`.perfetto-trace`, `.pb`, systrace, ftrace, Chrome JSON) o un problema de
rendimiento y el agente la usará. También puedes forzarla con `@perfetto`.

Ejemplos de prompt:

```text
> Analiza C:\traces\startup.pftrace y desglosa el arranque del hilo principal.

> ¿Qué causó los bloqueos de scheduling en C:\traces\jank.pftrace?

> Compara before.pftrace y after.pftrace y dime si la memoria creció.
```

Guía ampliada con casos y comandos: **[GUIA-USO.md](GUIA-USO.md)**.

## Estructura

```text
perfetto-opencode/
├── README.md          # este archivo
├── GUIA-USO.md        # casos de uso y comandos
├── install.py         # instalador ligero de la skill
├── install.ps1        # atajo PowerShell + PATH
└── .gitignore
```

La skill instalada contiene `SKILL.md`, referencias, *workflows* (memoria Android,
GPU) y `bin/trace_processor`.

## Actualizar

La skill se actualiza en cada release de Perfetto. Vuelve a ejecutar:

```powershell
python install.py
```

## Atribución

Perfetto es un proyecto de Google bajo licencia **Apache-2.0**. Este kit solo
distribuye el instalador y la documentación de uso; la skill y el binario son
del proyecto upstream.
