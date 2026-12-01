(function () {
  'use strict';
  var root = document.documentElement;

  // ---- theme -------------------------------------------------------------
  function isDark() {
    var t = root.getAttribute('data-theme');
    if (t) return t === 'dark';
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  }
  var themeBtn = document.getElementById('themeBtn');
  if (themeBtn) themeBtn.addEventListener('click', function () {
    var next = isDark() ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('chem-theme', next); } catch (e) {}
  });

  // ---- mobile menu -------------------------------------------------------
  var menuBtn = document.getElementById('menuBtn');
  if (menuBtn) menuBtn.addEventListener('click', function () { document.body.classList.toggle('nav-open'); });
  document.querySelectorAll('.side a').forEach(function (a) {
    a.addEventListener('click', function () { document.body.classList.remove('nav-open'); });
  });

  // ---- number the h2 sections -------------------------------------------
  var h2s = Array.prototype.slice.call(document.querySelectorAll('.page h2[id]'));
  h2s.forEach(function (h, i) {
    if (h.hasAttribute('data-nonum')) return;
    var s = document.createElement('span'); s.className = 'sn'; s.textContent = (i + 1) + '.';
    h.insertBefore(s, h.firstChild);
  });

  // ---- open / close every solution --------------------------------------
  var solBtn = document.getElementById('solBtn');
  if (solBtn) solBtn.addEventListener('click', function () {
    var all = document.querySelectorAll('details.sol');
    var anyClosed = Array.prototype.some.call(all, function (d) { return !d.open; });
    all.forEach(function (d) { d.open = anyClosed; });
    solBtn.textContent = anyClosed ? 'ซ่อนเฉลย' : 'เฉลยทั้งหมด';
  });

  // ---- sidebar search (filters chapters + section links) -----------------
  var search = document.getElementById('search');
  if (search) search.addEventListener('input', function () {
    var q = search.value.trim().toLowerCase();
    document.querySelectorAll('.side a').forEach(function (a) {
      a.classList.toggle('hidden', q && a.textContent.toLowerCase().indexOf(q) < 0);
    });
    if (q && h2s.length) {
      var hit = h2s.filter(function (h) {
        var sec = [], n = h.nextElementSibling;
        while (n && n.tagName !== 'H2') { sec.push(n.textContent); n = n.nextElementSibling; }
        return (h.textContent + sec.join(' ')).toLowerCase().indexOf(q) >= 0;
      });
      document.querySelectorAll('.side .toc a').forEach(function (a) {
        var on = hit.some(function (h) { return h.id === a.getAttribute('data-sec'); });
        a.classList.toggle('hidden', !on);
      });
    }
  });
  if (search) search.addEventListener('keydown', function (e) {
    if (e.key === 'Enter') {
      var first = document.querySelector('.side a:not(.hidden)[data-sec]') || document.querySelector('.side a.ch:not(.hidden)');
      if (first) first.click();
    }
  });

  // ---- scroll spy --------------------------------------------------------
  var tocLinks = {};
  document.querySelectorAll('.side .toc a').forEach(function (a) { tocLinks[a.getAttribute('data-sec')] = a; });
  if (h2s.length) {
    var current = null, ticking = false;
    var spy = function () {
      ticking = false;
      var best = h2s[0];
      h2s.forEach(function (h) { if (h.getBoundingClientRect().top < 160) best = h; });
      if (best !== current) {
        if (current && tocLinks[current.id]) tocLinks[current.id].classList.remove('active');
        current = best;
        var a = tocLinks[best.id];
        if (a) { a.classList.add('active'); if (a.scrollIntoViewIfNeeded) a.scrollIntoViewIfNeeded(false); }
      }
    };
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(spy); } }, { passive: true });
    spy();
  }

  // ---- math (KaTeX + mhchem) --------------------------------------------
  if (window.renderMathInElement) {
    renderMathInElement(document.querySelector('.page'), {
      delimiters: [
        { left: '\\[', right: '\\]', display: true },
        { left: '\\(', right: '\\)', display: false }
      ],
      throwOnError: false
    });
  }

  // ---- molecules (SmilesDrawer) -----------------------------------------
  if (window.SmilesDrawer) {
    var opts = { width: 150, height: 110, bondThickness: 1.1, fontSizeLarge: 7, fontSizeSmall: 5, padding: 8, compactDrawing: false, terminalCarbons: false, explicitHydrogens: false };
    document.querySelectorAll('svg[data-smiles]').forEach(function (svg, i) {
      var big = svg.closest('.mol.lg');
      var o = Object.assign({}, opts, big ? { width: 230, height: 140 } : {});
      if (svg.hasAttribute('data-terminal')) o.terminalCarbons = true;
      var drawer = new SmilesDrawer.SvgDrawer(o);
      if (!svg.id) svg.id = 'mol-' + i;
      SmilesDrawer.parse(svg.getAttribute('data-smiles'), function (tree) {
        drawer.draw(tree, svg.id, 'light');
      }, function (err) { console.warn('SMILES error', svg.getAttribute('data-smiles'), err); });
    });
  }
})();
