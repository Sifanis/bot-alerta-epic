# Aviso de juegos gratis de Epic por Discord

1. En Discord (en un servidor tuyo): Editar canal > Integraciones > Webhooks > Nuevo webhook > Copiar URL.
2. En github.com crea un repositorio **privado**.
3. Sube `epic.py`. Luego usa "Add file > Create new file", escribe como nombre
   `.github/workflows/epic.yml` y pega el contenido de ese archivo.
4. Settings > Secrets and variables > Actions > New repository secret:
   - `DISCORD_WEBHOOK`: la URL del paso 1.
   - `DISCORD_USER_ID` (opcional, para que te mencione): activa el Modo desarrollador
     en Discord (Ajustes > Avanzado), clic derecho en tu nombre > Copiar ID.
5. Pestaña Actions > "Aviso juegos gratis Epic" > Run workflow para probar.

No compartas la URL del webhook: quien la tenga puede escribir en tu canal.
