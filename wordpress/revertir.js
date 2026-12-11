// IMSA — revertir: restaura el contenido Bridge/WPBakery vigente el 11 dic 2026 y las portadas anteriores.
// Ejecutar en la consola de /wp-admin/ con sesión de Administrador. Después, reactivar Bridge en Apariencia > Temas.
(async () => {
  const BASE = 'https://raw.githubusercontent.com/aaronurpa/imsa-demo-kadence/main/wordpress/';
  const nonce = (window.wpApiSettings && wpApiSettings.nonce) || await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
  const H = { 'X-WP-Nonce': nonce, 'Content-Type': 'application/json' };
  const IDS = [14468,15897,14093,15765,15229,15940,15603,15950,15606,15955,15303,15963,15310,15966,15319,15970,16146,16179,16156,16181,16127,16171,16100,16126,15108,15973,15157,15976];
  const log = [];
  const RESP = await (await fetch(BASE + 'respaldo-bridge.json', { cache: 'no-store' })).json();
  for (const id of IDS) {
    const html = RESP[id];
    const r = await fetch('/wp-json/wp/v2/pages/' + id, { method: 'POST', headers: H, body: JSON.stringify({ content: html }) });
    log.push(id + (r.ok ? ' restaurada' : ' ERROR'));
  }
  const portadas = await (await fetch(BASE + 'proyectos-portadas.json', { cache: 'no-store' })).json();
  for (const [post, d] of Object.entries(portadas)) {
    const r = await fetch('/wp-json/wp/v2/posts/' + post, { method: 'POST', headers: H, body: JSON.stringify({ featured_media: d.actual }) });
    log.push('post ' + post + (r.ok ? ' portada original' : ' ERROR'));
  }
  console.log(log.join('\n'));
})();
