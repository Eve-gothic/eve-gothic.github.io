/* Odtwarzacz podcastu Eve — własny wygląd nad natywnym <audio> (bez JS zostaje zwykły odtwarzacz przeglądarki). */
(function () {
  function fmt(s) { if (!isFinite(s) || s < 0) return '–:––'; s = Math.floor(s); var h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), x = s % 60; return (h ? h + ':' + (m < 10 ? '0' : '') : '') + m + ':' + (x < 10 ? '0' : '') + x; }
  document.querySelectorAll('[data-pc]').forEach(function (box) {
    var a = box.querySelector('audio'), ui = box.querySelector('.pc-ui'); if (!a || !ui) return;
    var btn = ui.querySelector('[data-pc-toggle]'), seek = ui.querySelector('[data-pc-seek]'), cur = ui.querySelector('[data-pc-cur]'), dur = ui.querySelector('[data-pc-dur]');
    a.controls = false; ui.hidden = false; box.classList.add('pc-ready');
    var dragging = false;
    function paint() {
      var d = a.duration, p = d ? a.currentTime / d : 0;
      if (!dragging) seek.value = Math.round(p * 1000);
      seek.style.setProperty('--p', (p * 100).toFixed(2) + '%');
      cur.textContent = fmt(a.currentTime); dur.textContent = fmt(d);
    }
    function state() {
      var on = !a.paused && !a.ended;
      box.classList.toggle('playing', on);
      btn.setAttribute('aria-label', on ? btn.dataset.pauseLabel : btn.dataset.playLabel);
    }
    btn.addEventListener('click', function () {
      if (a.paused || a.ended) { document.querySelectorAll('[data-pc] audio').forEach(function (o) { if (o !== a) o.pause(); }); a.play().catch(function () {}); }
      else a.pause();
    });
    seek.addEventListener('input', function () { dragging = true; var d = a.duration; if (d) { cur.textContent = fmt(seek.value / 1000 * d); seek.style.setProperty('--p', (seek.value / 10).toFixed(2) + '%'); } });
    seek.addEventListener('change', function () { var d = a.duration; if (d) a.currentTime = seek.value / 1000 * d; dragging = false; paint(); });
    ['timeupdate', 'durationchange', 'loadedmetadata', 'seeked'].forEach(function (e) { a.addEventListener(e, paint); });
    ['play', 'pause', 'ended'].forEach(function (e) { a.addEventListener(e, state); });
    a.addEventListener('error', function () { a.controls = true; ui.hidden = true; box.classList.remove('pc-ready'); });
    if (a.preload !== 'metadata') a.preload = 'metadata';
    paint(); state();
  });
})();
