// La barra fissa su iPhone esce quando il piè di pagina (con il suo pulsante per l'App Store) è sullo schermo:
// due inviti allo stesso download, uno sopra l'altro, non servono. system.js la riporta su quando si torna in alto.
const bar = document.querySelector('body > nav.actionbar');
const foot = document.querySelector('footer.closing');
if (bar && foot && 'IntersectionObserver' in window && matchMedia('(max-width: 639px)').matches) {
  let on = false;
  const hide = () => { if (on && bar.dataset.bar !== 'hidden') { bar.dataset.bar = 'hidden'; bar.inert = true; } };
  new IntersectionObserver((es) => { on = es.some((e) => e.isIntersecting); hide(); }, { rootMargin: '0px 0px -64px 0px' }).observe(foot);
  new MutationObserver(hide).observe(bar, { attributes: true, attributeFilter: ['data-bar'] });
}
