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

    // Enrich the demo-only teaching views without changing the source application.
    fetch(new URL('fiches.json', location.href))
      .then(response => {
        if (!response.ok) throw new Error('Catalogue fictif indisponible');
        return response.json();
      })
      .then(entries => {
        if (!Array.isArray(entries) || entries.length !== 13) return;
        const mount = () => {
          for (const id of ['titre-pedagogie', 'titre-fiches']) {
            const heading = document.getElementById(id);
            const section = heading?.closest('.page-carte');
            if (!section || section.querySelector('.catalogue-d02')) continue;
            const panel = document.createElement('section');
            panel.className = 'catalogue-d02';
            Object.assign(panel.style, {
              margin: '16px 0 24px', padding: '20px', border: '2px solid #138d93',
              borderRadius: '12px', background: '#f2faf9'
            });
            const title = document.createElement('h3');
            title.textContent = '13 fiches fictives · D-02';
            panel.append(title);
            const note = document.createElement('p');
            note.textContent = 'Catalogue de démonstration indépendant des enregistrements simulés ci-dessous. Documents sans valeur pédagogique ou institutionnelle.';
            panel.append(note);
            const list = document.createElement('div');
            Object.assign(list.style, {
              display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(190px, 1fr))', gap: '8px'
            });
            for (const entry of entries) {
              const item = document.createElement('a');
              item.href = new URL(entry.pdf, location.href).href;
              item.target = '_blank';
              item.rel = 'noopener';
              item.textContent = `Fiche ${String(entry.numero).padStart(2, '0')} · ${entry.titre}`;
              Object.assign(item.style, {
                display: 'block', padding: '9px', background: 'white',
                border: '1px solid #c7d9dc', borderRadius: '6px', color: '#172858'
              });
              list.append(item);
            }
            panel.append(list);
            heading.closest('.entete-module')?.after(panel);
          }
        };
        mount();
        new MutationObserver(mount).observe(document.body, {childList: true, subtree: true});
      })
      .catch(() => { /* The standalone catalogue remains available via the fixed link. */ });
  });
})();
