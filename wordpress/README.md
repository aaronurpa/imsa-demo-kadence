# WQ-IMSA-022 — Paquete de publicación en WordPress (Kadence + Gutenberg)

Preparado el 11 dic 2026 a partir del WordPress vigente (Bridge activo) y de las 28 revisiones
Gutenberg del 4 nov 2026. Nada de esta carpeta se ha aplicado todavía en producción.

## Contenido
| Archivo | Qué es |
|---|---|
| paginas/<ID>.html | Contenido final de las 28 páginas (14 ES + 14 EN), mismos IDs y slugs. Base: revisión del 4 nov + mejoras de la demo (acciones del hero, proyectos destacados, enlaces por idioma, correcciones EN, tarjetas EN de proyectos). |
| respaldo-bridge/<ID>.html | Contenido WPBakery vigente el 11 dic 2026 de esas 28 páginas (reversión). |
| kadence-adicional.css | CSS adicional para Apariencia > Personalizar > CSS adicional (tema hijo IMSA + ajustes 4 nov + dirección visual 2026 + adaptación a Kadence). |
| proyectos-portadas.json | Imagen destacada horizontal elegida para cada uno de los 11 proyectos (y la anterior, para revertir). |
| aplicar.js / revertir.js | Scripts para la consola de /wp-admin/ (sesión de Administrador). |

## Orden de publicación
1. Punto de recuperación: UpdraftPlus > Hacer copia ahora (solo base de datos, almacenamiento remoto S3 ya configurado). Comprobar que aparece en «Copias existentes».
2. Apariencia > Temas > Añadir: instalar **Kadence** (repositorio oficial). No borrar Bridge ni Bridge Child.
3. Ajustes > Escritura (Classic Editor): permitir el editor de bloques para páginas, o desactivar Classic Editor.
4. Plugins > Añadir: **Polylang** (oficial). Idiomas: Español (predeterminado) e Inglés. URL: «El idioma se establece a partir del contenido» (no cambia ninguna URL). Asignar Inglés a las 14 páginas EN y enlazar cada par: / ↔ /home-2/, /nosotros/ ↔ /about-us/, /servicios/ ↔ /services/, /ingenieria/ ↔ /engineering/, /construccion-3/ ↔ /construction/, /mantenimiento-preventivo|predictivo|correctivo/ ↔ /preventive|predictive|corrective-maintenance/, /facility-management/ ↔ /facility-management-services/, /outsourcing/ ↔ /outsourcing-services/, /imcontrol/ ↔ /imcontrol-software/, /imtrack/ ↔ /imtrack-app/, /proyectos/ ↔ /projects/, /contacto/ ↔ /contacts/. Las entradas de proyectos quedan en Español.
5. Menús: 186 (ES) sin cambios de destino. 187 (EN): subir Home, About us, Services (con sus hijos), Projects y Contact al nivel superior y eliminar el contenedor «English (#)». Ubicaciones Kadence: Primary ES = 186, Primary EN = 187; Footer igual por idioma. Añadir el «Selector de idioma» de Polylang (mostrar nombres, ocultar idioma actual) al menú «Secondary/Top».
6. Activar Kadence. Personalizar: logotipo 16692 (2026/11/imsa_logo_20206_420.png), logotipo móvil 16694; cabecera: fila superior (menú secundario con selector de idioma, fondo #061f36), fila principal (logo · menú principal · botón «COTIZAR» → /contacto/, en EN «Request a quote» → /contacts/ si se usa un menú/ botón por idioma); colores: paleta 1 #0B4675, 2 #28B97C, 3 #092B4B, 4 #252B30, 5 #4A5560, 7 #E8EDF0, 8 #F4F7F9, 9 #FFFFFF; tipografía Inter; páginas sin título y a ancho completo (el script lo fija por página); pie: menú + texto de contacto. Pegar kadence-adicional.css en CSS adicional y publicar.
7. Ejecutar aplicar.js en la consola de /wp-admin/. Purgar caché (WP-Optimize / Autoptimize).
8. Verificar sin sesión: las 28 URL + 11 proyectos + 4 Portfolio con 200, menús por idioma, selector a la página equivalente, CF7 16633/16635 (envío real de prueba), mapa en /contacto/, móvil y escritorio.

## Reversión
Activar Bridge (Apariencia > Temas) y ejecutar revertir.js. Cada página conserva además sus revisiones de WordPress. La copia de UpdraftPlus del paso 1 restaura la base de datos completa si hiciera falta.

## Puntos que deben confirmarse
- ISO: la página EN decía 9001:2008 y la ES 9001:2015; el paquete usa 9001:2015 en ambas. Confirmar la vigencia con IMSA.
- Las fichas de proyecto solo existen en español; /projects/ enlaza a ellas con resúmenes en inglés.
- El envío real de CF7 depende de Easy WP SMTP; documentar el resultado de la prueba.
