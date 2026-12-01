# IMSA — Handoff de demo a WordPress (Kadence + Gutenberg)

## Qué es y qué no es

La URL de Cloudflare Pages es una **demostración estática** generada a partir de
las revisiones WordPress/Gutenberg del 4 de noviembre de 2026. NO es WordPress, NO
se importa como tema completo ni debe sustituir por FTP a la instalación actual.
La demo no envía formularios, no modifica bases de datos y está en noindex.

## Componentes reutilizables

- \`fuente/datos-4nov.json\`: las 28 páginas de las revisiones ES/EN y los datos
  públicos de 11 proyectos y cuatro fichas Portfolio usados en la demo.
- \`src/imsa-hijo.css\`: referencia del CSS de Kadence de la modernización.
  Es CSS, no prueba de que el tema hijo esté instalado en producción.
- \`src/ajustes-4nov.css\`: ajustes de aspecto del 4 de noviembre.
- \`src/imsa-ingenieria-2026.css\`: mejoras visuales de la demo inspiradas en
  el enfoque corporativo-industrial de Hilti, **sin copiar elementos de Hilti**.
- \`build.py\`: composición de la demo, navegación bilingüe, menús, portadas
  horizontales de las galerías y 11 resúmenes de proyecto en inglés.
- \`scripts/qa_demo.py\`: controles automáticos de rutas, menús e idiomas.

## Implementación en imsapanama.com, cuando exista Administrador WordPress

1. Confirmar con responsable IMSA que se aprueba reactivar Kadence. El WordPress
   de producción actualmente está en Bridge y tiene modificaciones de admin
   realizadas posteriormente que NO deben sobrescribirse.
2. Mantener y comprobar la recuperación del estado vigente antes de publicar.
   No restaurar bases de datos antiguas indiscriminadamente.
3. Reinstalar Kadence estable/compatible desde el repositorio oficial, recuperar
   configuraciones guardadas, **conservar Bridge como fallback**.
4. Restaurar los 28 contenidos de revisiones Gutenberg según los IDs ya
   documentados en ClickUp WQ-IMSA-015. Mantener ID y slug por idioma.
5. Validar menús WordPress ES 186 y EN 187, páginas 14 + 14, 11 posts,
   8 Portfolio existentes, imágenes, links, logos posteriores 16692–16695,
   mapa en Contacto y formularios CF7 ES 16633 y EN 16635.
6. Adaptar a Kadence las mejoras visuales del CSS de la demo tras pruebas en
   staging. No trasladar sin revisar selectores de clases y estilos específicos
   del HTML estático.
7. Las 11 fichas resumidas de proyecto EN nuevas son **páginas extras de demo**
   y no aparecen automáticamente en WordPress. Publicarlas en WordPress solo
   tras decidir su estructura de contenido, enlaces, slugs y traducciones.
8. Verificar vigencia documental de certificaciones ISO antes de hacer
   afirmaciones oficiales. La versión inglesa antigua hablaba de ISO 9001:2008
   y la española de 9001:2015.
9. Configurar SMTP y hacer envíos reales de prueba únicamente cuando el
   administrador autorice credenciales y el dominio de correo esté listo.
10. Revisar desktop/móvil, accesibilidad, sitemap, canonical/SEO y redirecciones;
    publicar Kadence con opción de reversión probada.

## Publicación de la demo

Sitio: https://imsa-demo-kadence.pages.dev/
Repositorio: https://github.com/aaronurpa/imsa-demo-kadence

Build Cloudflare Pages:

\`\`\`sh
python3 build.py site && bash descargar-imagenes.sh site
\`\`\`

Directorio: \`site\`. El sitio antiguo seguirá visible hasta publicar
otro despliegue. Si la integración GitHub–Cloudflare está desconectada,
un operador ya autenticado en Cloudflare puede usar el flujo soportado
por su cuenta o Wrangler:

\`\`\`sh
npx wrangler pages deploy site --project-name=imsa-demo-kadence
\`\`\`

Requiere sesión/token legítimos en Cloudflare; NO incluir credenciales en
GitHub ni en la demo. Para automatización posterior, reautorizar la GitHub App
de Cloudflare desde la cuenta titular.

## Control de calidad

GitHub Actions: \`.github/workflows/demo-qa.yml\`.
Genera el sitio sin tocar WordPress y verifica el número de rutas, idiomas,
navegación y enlaces estáticos locales. La apariencia requiere también
validación visual tras el despliegue de cada nueva versión.
