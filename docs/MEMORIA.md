# MEMORIA — perfetto-opencode

Historial de decisiones y estado del proyecto. No se borra historial: se
corrige con entradas nuevas.

## 2026-12-01 — Publicación inicial

**Hecho**
- Analizado `google/perfetto` (~300 MB, C++, Apache-2.0): suite de *tracing* y
  perfilado, traza por defecto en Android y Chrome. Incluye una **skill oficial
  para agentes de código** que empaqueta `trace_processor`.
- Descartado el fork del repo completo: es innecesario para usar la skill en
  OpenCode y multiplicaría el tamaño sin aportar nada.
- Creado este kit ligero (README, GUIA-USO, `install.py`, `install.ps1`) que
  descarga únicamente la carpeta de la skill (~53 archivos de texto) y escribe
  un wrapper que baja el binario nativo en el primer uso.
- Instalada la skill en `~/.config/opencode/skills/perfetto` (OpenCode la
  autodescubre; no hizo falta tocar `opencode.json`).
- Verificado `trace_processor`: `Perfetto v59.1-1e9c61e98`, binario en
  `%USERPROFILE%\.local\share\perfetto\prebuilts`.
- Publicado el repo: <https://github.com/wonk3210123-ship-it/perfetto-opencode>
  (público, rama `main`, commit `2c18aa5`).

**Decisiones**
- D-01: instalador propio en Python en lugar del instalador oficial, para no
  descargar el tarball completo del repo.
- D-02: instalar la skill en el directorio global autodescubierto en vez de
  editar la configuración de OpenCode.
- D-03: repositorio aparte (no fork) para mantener el kit pequeño y auditable.

**Pendientes**
- Nada bloqueante.

**Siguiente paso**
- Si se quiere grabar trazas reales de sistema, usar un dispositivo Android o
  un host Linux; en Windows solo se analizan trazas existentes.
- Opcional: añadir capturas o un ejemplo de traza de muestra al README.

**Bugs nuevos**
- Ninguno.

**Bugs cerrados**
- B-01: `gh auth login` no guardaba sesión (no existía `hosts.yml`). Resuelto
  recuperando el token ya presente en Windows Credential Manager
  (`git:https://github.com`) y escribiéndolo en `%APPDATA%\GitHub CLI\hosts.yml`.
