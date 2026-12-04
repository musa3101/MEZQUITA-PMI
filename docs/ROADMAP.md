# ROADMAP Mezquita Arrahma

## Tareas Completadas
- Rediseño general V2 de la portada.
- Integración del calendario dinámico del Ramadán (cálculo lunar sin APIs externas) y protección anti-caché en `ramadan.html`.
- Actualización de assets del Hero para optimización multidispositivo (Móvil, Tablet, Ordenador).
- Botones compactos de horarios y descarga del horario mensual.
- Soporte completo para multilenguaje en 6 idiomas (`es`, `ar`, `fr`, `en`, `bn`, `ur`) con RTL.
- Solución al bug de visualización del carrusel del Hero en iOS Safari RTL y optimización de fluidez (`requestAnimationFrame`, `100svh - 72px`).
- Bloqueo real del fondo (`ScrollLock`) en loader, menú móvil, Jutba y modales + memoria de scroll al volver atrás o recargar.
- Separadores decorativos marroquíes (Zellige), tarjetas de Horarios, catálogo de 14 Suras con filtrado y sección Jutba del Viernes con modal ES/AR/FR/EN/BN/UR.
- Nueva mini sección **Clases de Corán e Islam** (Sábados y Domingos, `10:00 – 12:00`).
- Página dedicada para documentos legales (`legal.html`) y eliminación del botón flotante de WhatsApp.
- Arquitectura tipográfica editorial de 3 niveles: **Boska** (titulares), **Satoshi** (UI/horarios `tabular-nums`), **IBM Plex Sans** (legales) + **IBM Plex Sans Arabic / Amiri / Noto Sans Bengali**.
- Sincronización en vivo con Mawaqit (12 meses + Yumuah `13:30`) y cron automático diario en GitHub Actions hacia `dev`.
- Auditoría de seguridad y privacidad (Clarity opt-in, limpieza Supabase, cabeceras HSTS/Permissions-Policy, limpieza de raíz y `.gitignore`).
- Despliegue verificado en Cloudflare Pages (`https://mezquita-arrahma.pages.dev/`).

## Tareas en Progreso
- Validación en dispositivo móvil real sobre la versión publicada en Cloudflare Pages.

## Próximas Mejoras Prioritarias
- Corregir dominio en `sitemap.xml`, `robots.txt` y metadatos `og:url` / JSON-LD (`https://mezquita-arrahma.pages.dev/` o dominio final).
- Nuevas publicaciones de Jutbas semanales a medida que el Imán las comparta.
- Refinar SEO, Structured Data para eventos comunitarios y políticas adicionales de CSP si se requieren.
