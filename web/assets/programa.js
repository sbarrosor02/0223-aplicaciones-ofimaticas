/* Word o LibreOffice Writer (0223, Tema 2, desde el 15/12/2026). Solo de este repositorio.
   Se carga en <head> sin defer para elegir la versión antes de pintar la página.
   La elección se guarda en este navegador y vale para todas las páginas del tema.
   Por defecto, Writer: es el programa del aula desde que se acabaron las licencias de Office. */
(function () {
  var CLAVE = 'programa-0223';
  var raiz = document.documentElement;

  function leer() {
    try { var v = localStorage.getItem(CLAVE); return v === 'word' || v === 'writer' ? v : 'writer'; }
    catch (e) { return 'writer'; }
  }
  function guardar(v) {
    try { localStorage.setItem(CLAVE, v); } catch (e) { /* sin almacenamiento: vale para esta página */ }
  }

  raiz.setAttribute('data-programa', leer());

  function montar() {
    if (document.querySelector('.programa-elige')) return;
    var caja = document.createElement('div');
    caja.className = 'programa-elige';
    caja.setAttribute('role', 'group');
    caja.setAttribute('aria-label', 'Programa que usas');
    caja.innerHTML =
      '<p><strong>¿Qué programa usas?</strong> Las rutas de menú, los atajos y los formatos de archivo cambian según el que elijas.</p>' +
      '<span class="programa-botones">' +
      '<button type="button" data-programa="writer">LibreOffice Writer</button>' +
      '<button type="button" data-programa="word">Microsoft Word</button></span>';
    var antes = document.querySelector('.aula-herramientas') || document.querySelector('header.cab');
    if (antes && antes.parentNode) antes.parentNode.insertBefore(caja, antes.nextSibling);
    else (document.getElementById('contenido') || document.body).prepend(caja);

    function pintar() {
      var actual = raiz.getAttribute('data-programa');
      caja.querySelectorAll('button').forEach(function (b) {
        b.setAttribute('aria-pressed', b.getAttribute('data-programa') === actual ? 'true' : 'false');
      });
    }
    caja.addEventListener('click', function (ev) {
      var b = ev.target.closest('button[data-programa]');
      if (!b) return;
      var v = b.getAttribute('data-programa');
      raiz.setAttribute('data-programa', v);
      guardar(v);
      pintar();
    });
    pintar();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', montar);
  else montar();
})();
