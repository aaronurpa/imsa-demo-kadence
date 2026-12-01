(function () {
	var drawer = document.getElementById('mobile-drawer');
	var abrir = document.querySelector('.menu-toggle-open');
	var cerrar = document.querySelector('.menu-toggle-close');
	function estado(abierto) {
		if (!drawer) return;
		drawer.hidden = !abierto;
		if (abrir) abrir.setAttribute('aria-expanded', abierto ? 'true' : 'false');
		document.body.style.overflow = abierto ? 'hidden' : '';
	}
	if (abrir) abrir.addEventListener('click', function () { estado(true); });
	if (cerrar) cerrar.addEventListener('click', function () { estado(false); });
	if (drawer) drawer.addEventListener('click', function (e) { if (e.target === drawer) estado(false); });
	document.addEventListener('keydown', function (e) { if (e.key === 'Escape') estado(false); });

	// Submenús en pantallas táctiles: el primer toque sobre un elemento con hijos lo abre.
	document.querySelectorAll('.header-navigation .menu-item-has-children > a').forEach(function (a) {
		a.addEventListener('click', function (e) {
			var li = a.parentElement;
			if (a.getAttribute('href') === '#' || (window.matchMedia('(hover: none)').matches && !li.classList.contains('abierto'))) {
				e.preventDefault();
				li.parentElement.querySelectorAll(':scope > li.abierto').forEach(function (o) { if (o !== li) o.classList.remove('abierto'); });
				li.classList.toggle('abierto');
			}
		});
	});
	document.addEventListener('click', function (e) {
		if (!e.target.closest('.header-navigation')) document.querySelectorAll('.header-navigation li.abierto').forEach(function (o) { o.classList.remove('abierto'); });
	});

	// Formularios de la demostración: nunca se envían.
	document.querySelectorAll('.imsa-form-demo form').forEach(function (f) {
		f.addEventListener('submit', function (e) { e.preventDefault(); });
	});
})();
