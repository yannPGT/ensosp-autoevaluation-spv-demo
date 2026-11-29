// Served only by the isolated demonstration repository.
(() => {
  const params = new URLSearchParams(location.search);
  if (!params.has('demo')) {
    params.set('demo', '1');
    location.replace(`${location.pathname}?${params}${location.hash}`);
    return;
  }
  document.addEventListener('DOMContentLoaded', () => {
    const link = document.createElement('a');
    link.href = new URL('fiches/', location.href).href;
    link.textContent = '13 fiches fictives · démonstration';
    link.setAttribute('aria-label', 'Ouvrir les 13 fiches fictives de démonstration');
    Object.assign(link.style, {
      position: 'fixed', right: '16px', bottom: '16px', zIndex: '10000',
      padding: '12px 16px', borderRadius: '12px', background: '#172858',
      color: 'white', font: '700 14px Arial, sans-serif',
      boxShadow: '0 4px 14px #10244b55', textDecoration: 'none'
    });
    document.body.append(link);
  });
})();
