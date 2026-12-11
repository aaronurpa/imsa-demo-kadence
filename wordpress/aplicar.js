// IMSA — aplicar contenidos Kadence/Gutenberg en imsapanama.com
// Ejecutar en la consola del navegador con sesión de Administrador, en una página de /wp-admin/.
// Requisitos previos (ver README): Kadence instalado y Editor de bloques permitido.
// Cada actualización crea una revisión de WordPress; revertir.js restaura el contenido Bridge/WPBakery.
(async () => {
  const BASE = 'https://raw.githubusercontent.com/aaronurpa/imsa-demo-kadence/main/wordpress/';
  const nonce = (window.wpApiSettings && wpApiSettings.nonce) || await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
  const H = { 'X-WP-Nonce': nonce, 'Content-Type': 'application/json' };
  const IDS = [14468,15897,14093,15765,15229,15940,15603,15950,15606,15955,15303,15963,15310,15966,15319,15970,16146,16179,16156,16181,16127,16171,16100,16126,15108,15973,15157,15976];
  const KAD = { _kad_post_title: 'hide', _kad_post_layout: 'fullwidth', _kad_post_content_style: 'unboxed', _kad_post_vertical_padding: 'hide' };
  const log = [];
  const PAG = await (await fetch(BASE + 'paginas.json', { cache: 'no-store' })).json();
  for (const id of IDS) {
    const html = PAG[id];
    if (!html.startsWith('<!-- wp:')) { log.push(id + ' OMITIDA (contenido inesperado)'); continue; }
    let ok = false;
    for (let i = 0; i < 3 && !ok; i++) {
      const r = await fetch('/wp-json/wp/v2/pages/' + id, { method: 'POST', headers: H, body: JSON.stringify({ content: html, meta: KAD }) });
      ok = r.ok; if (!ok) await new Promise(s => setTimeout(s, 1500));
    }
    log.push(id + (ok ? ' OK' : ' ERROR'));
  }
  const portadas = await (await fetch(BASE + 'proyectos-portadas.json', { cache: 'no-store' })).json();
  for (const [post, d] of Object.entries(portadas)) {
    const r = await fetch('/wp-json/wp/v2/posts/' + post, { method: 'POST', headers: H, body: JSON.stringify({ featured_media: d.media }) });
    log.push('post ' + post + ' portada ' + d.media + (r.ok ? ' OK' : ' ERROR'));
  }
  console.log(log.join('\n'));
  return log.filter(l => /ERROR|OMITIDA/.test(l)).length + ' incidencias';
})();
