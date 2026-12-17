// Places the red numbered markers on each anatomy figure, pointing at the part they describe.
(function () {
  var SIZE = 28, GAP = 14;

  function place(fig) {
    fig.querySelectorAll('.marker, .leader').forEach(function (n) { n.remove(); });
    var spec = JSON.parse(fig.getAttribute('data-anatomy'));
    var zoom = fig.querySelector('.anatomy-zoom');
    var F = fig.getBoundingClientRect();
    var outerEl = zoom.querySelector(spec.outer) || zoom.firstElementChild;
    var O = outerEl.getBoundingClientRect();
    var ringPad = 6; // focus ring sits just outside the element
    var top = O.top - F.top - ringPad - GAP - SIZE;
    var bottom = O.bottom - F.top + ringPad + GAP;

    spec.marks.forEach(function (m) {
      var el = zoom.querySelector(m.sel);
      if (!el) return;
      var R = el.getBoundingClientRect();
      var frac = m.frac == null ? 0.5 : m.frac;
      var x = R.left - F.left + R.width * frac;
      var marker = document.createElement('span');
      marker.className = 'marker';
      marker.setAttribute('aria-hidden', 'true');
      marker.textContent = m.n;
      var leader = document.createElement('span');
      leader.className = 'leader';
      var edgeTop = R.top - F.top - (m.ring ? ringPad : 0);
      var edgeBottom = R.bottom - F.top + (m.ring ? ringPad : 0);
      if (m.side === 'top') {
        marker.style.top = top + 'px';
        leader.style.top = (top + SIZE) + 'px';
        leader.style.height = Math.max(1, edgeTop - (top + SIZE)) + 'px';
      } else {
        marker.style.top = bottom + 'px';
        leader.style.top = edgeBottom + 'px';
        leader.style.height = Math.max(1, bottom - edgeBottom) + 'px';
      }
      marker.style.left = (x - SIZE / 2) + 'px';
      leader.style.left = Math.round(x) + 'px';
      fig.appendChild(leader);
      fig.appendChild(marker);
    });
  }

  function all() { document.querySelectorAll('[data-anatomy]').forEach(place); }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(all); else window.addEventListener('load', all);
  window.addEventListener('resize', all);
})();
