/* Browser version of the Omniread shield and quote check. Same rules file as the Python tool; parity is tested.
   By Atomos Technologies. */
(function (root) {
  var FLAG = /\u{1F3F4}[\u{E0020}-\u{E007E}]+\u{E007F}/gu, TAGS = /[\u{E0000}-\u{E007F}]+/gu;
  var INVIS = /[\u200b\u2060-\u2064\ufeff\u202a-\u202e\u2066-\u2069\u180e]+/g, VS = /[\ufe00-\ufe0f\u{E0100}-\u{E01EF}]{3,}/gu;
  function scan(text, rules) {
    var found = [], flags = [];
    function add(level, label, sample) {
      if (!found.some(function (f) { return f.label === label; })) found.push({ level: level, label: label, sample: (sample || '').split(/\s+/).filter(Boolean).join(' ').slice(0, 120) });
    }
    var kept = text.replace(FLAG, function (m) { flags.push(m); return '\x00'; });
    var runs = kept.match(TAGS);
    if (runs) {
      var secret = Array.from(runs.join('')).map(function (c) { return c.codePointAt(0); }).filter(function (c) { return c >= 0xE0020 && c <= 0xE007E; }).map(function (c) { return String.fromCharCode(c - 0xE0000); }).join('');
      add('danger', 'invisible characters that spell a hidden message', secret || '(no readable text)');
    }
    if (kept.match(VS)) add('caution', 'a run of invisible characters', '');
    var count = (kept.match(INVIS) || []).join('').length;
    if (count > 8) add('caution', 'many invisible characters', count + ' characters');
    var clean = kept.replace(TAGS, '').replace(INVIS, '').replace(VS, '');
    flags.forEach(function (f) { clean = clean.replace('\x00', f); });
    clean = clean.split('\x00').join('');
    ['danger', 'caution'].forEach(function (level) {
      rules[level].forEach(function (r) { var m = new RegExp(r[1], 'im').exec(clean); if (m) add(level, r[0], m[0]); });
    });
    return { text: clean, found: found, level: found.some(function (f) { return f.level === 'danger'; }) ? 'danger' : found.length ? 'caution' : 'none' };
  }
  function plain(t) {
    return t.normalize('NFKC').replace(/[\u2018\u2019\u201b\u02bc]/g, "'").replace(/[\u201c\u201d\u201e]/g, '"').replace(/[\u2010-\u2015\u2212]/g, '-').split(/\s+/).filter(Boolean).join(' ').toLowerCase();
  }
  function quoteIn(quote, text) {
    var hay = plain(text), at = 0;
    var parts = quote.split(/\s*(?:\[\s*(?:\.\.\.|\u2026)\s*\]|\.\.\.|\u2026)\s*/).map(plain).filter(function (p) { return p.replace(/[ .,;:!?]/g, ''); }).map(function (p) { return p.replace(/[.,;:!?]+$/, ''); });
    if (!parts.length) return false;
    return parts.every(function (p) { var i = hay.indexOf(p, at); if (i < 0) return false; at = i + p.length; return true; });
  }
  var api = { scan: scan, quoteIn: quoteIn };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.Omniread = api;
})(typeof window === 'undefined' ? this : window);
