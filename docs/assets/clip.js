/* The Omniread button. Runs only when the person presses it, on the page they have open.
   It copies the text already on their screen to their own clipboard. It sends nothing anywhere,
   loads nothing, scrolls nothing and reads no cookies. By Atomos Technologies. */
(function () {
  var host = location.hostname.replace(/^www\./, ''), MAX = 200000;
  function is(d) { return host === d || host.slice(-d.length - 1) === '.' + d; }
  function clean(s) { return (s || '').replace(/[ \t\u00a0]+/g, ' ').replace(/ ?\n ?/g, '\n').replace(/\n{3,}/g, '\n\n').trim(); }
  function seen(n) { var r = n.getBoundingClientRect(); return r.width > 0 && r.height > 0; }
  function all(sel) { return [].slice.call(document.querySelectorAll(sel)).filter(seen); }
  function join(list) {
    var out = [];
    list.forEach(function (n) { var t = clean(n.innerText); if (t && out.indexOf(t) < 0) out.push(t); });
    return out.join('\n\n');
  }
  function biggest(sel) {
    return all(sel).map(function (n) { return clean(n.innerText); }).sort(function (a, b) { return b.length - a.length; })[0] || '';
  }
  var took = 'visible page', text = clean(String(window.getSelection ? window.getSelection() : ''));
  if (text.length > 20) took = 'selected text';
  else {
    text = '';
    if (is('x.com') || is('twitter.com')) { text = join(all('article[data-testid="tweet"]')); took = 'visible posts and replies'; }
    else if (is('youtube.com')) {
      text = biggest('ytd-transcript-renderer, ytd-engagement-panel-section-list-renderer[target-id*="transcript"], transcript-segment-list-view-model');
      took = 'transcript';
      if (text.length < 40) { text = join(all('#above-the-fold, #comments')); took = 'title, description and visible comments'; }
    }
    if (text.length < 40) { text = biggest('main, [role="main"], article'); took = 'visible page'; }
    if (text.length < 200) { var body = clean(document.body.innerText); if (body.length > text.length) text = body; }
  }
  var canon = document.querySelector('link[rel="canonical"]'), url = location.href.split('#')[0];
  if (canon && /^https?:/.test(canon.href) && canon.href.indexOf(location.origin) === 0 && canon.href.length > location.origin.length + 1) url = canon.href;
  var cut = text.length > MAX;
  var words = text ? text.split(/\s+/).length : 0;
  var clip = ['OMNIREAD CLIP 1', 'URL: ' + url, 'Title: ' + clean(document.title).replace(/\n/g, ' '), 'Site: ' + host,
    'Clipped: ' + new Date().toISOString(), 'Took: ' + took + (cut ? ', cut at ' + MAX + ' characters' : ''), '---',
    text.slice(0, MAX)].join('\n');
  function toast(msg) {
    var box = document.createElement('div'), root = box.attachShadow ? box.attachShadow({ mode: 'closed' }) : box, d = document.createElement('div');
    d.style.cssText = 'all:initial;position:fixed;z-index:2147483647;right:20px;bottom:20px;max-width:330px;padding:14px 18px;background:#07090E;color:#EEF0FA;border-left:5px solid #FFD43B;font:500 15px/1.45 system-ui,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.35)';
    d.textContent = msg; root.appendChild(d); document.documentElement.appendChild(box);
    setTimeout(function () { box.remove(); }, 5000);
  }
  function old() {
    var t = document.createElement('textarea'), ok = false;
    t.value = clip; t.style.cssText = 'position:fixed;top:0;left:0;opacity:0'; document.body.appendChild(t); t.select();
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    t.remove(); return ok;
  }
  if (!words) { toast('Omniread found no text here. Select the part you want, then press the button again.'); return; }
  var done = 'Copied ' + words.toLocaleString('en') + ' words (' + took + '). Now paste into your AI. Atomos Omniread';
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(clip).then(function () { toast(done); }, function () { toast(old() ? done : 'Your browser blocked the copy. Select the text and copy it by hand.'); });
  else toast(old() ? done : 'Your browser blocked the copy. Select the text and copy it by hand.');
})();
