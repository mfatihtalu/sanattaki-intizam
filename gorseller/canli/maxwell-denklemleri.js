/* Maxwell denklemleri (kart: yasa.maxwell-denklemleri). Boşlukta ilerleyen elektromanyetik dalga:
 * elektrik alan (E, kırmızı) ve manyetik alan (B, mavi) birbirine ve yayılma yönüne dik, aynı fazda
 * salınır. Frekans değişse de dalga aynı hızla (c = 1/√(μ₀ε₀)) ilerler; yalnız dalga boyu değişir. */
(function () {
  "use strict";
  var C = window.Canli, R = C.renk;
  var kap = document.getElementById("canli");
  if (!kap) return;
  var t = C.tuval(kap, 0.48, 250, 360);
  var den = C.denetim(kap);
  var okuma = C.okuma(kap);
  var faz = 0, HIZ = 1.6, LAMBDA = 3.2;          // ekranda ilerleme hızı (birim/s) ve frekans ×1'deki dalga boyu (şematik)
  var f = C.kaydirici(den, {
    etiket: "Frekans", min: 0.5, max: 2, adim: 0.25, deger: 1,
    bicim: function (v) { return "× " + C.sayi(v, 2); }, degisti: function () { ciz(); }
  });
  C.not(kap, "Alan okları birbirine ve yayılma yönüne diktir; boyları ve dalganın ekrandaki hızı şematiktir. Gerçek hız c = 1/√(μ₀ε₀) her frekansta aynıdır.");

  function ciz() {
    var ctx = t.ctx, W = t.W, H = t.H;
    C.temizle(t);
    // Eğik izdüşüm: x yayılma yönü (yatay), z yukarı (E), y derinlik (B; ekranda sol-aşağı çapraz)
    var L = 6, s = Math.min(W / (L * 1.2), H / 3.4), cx = W * 0.5, cy = H * 0.54;
    function P(x, y, z) { return [cx + s * (x - 0.3 * y), cy - s * (z - 0.42 * y)]; }
    var k = 2 * Math.PI * f.deger() / LAMBDA, A = 0.8;   // dalga sayısı
    function sinyal(x) { return Math.sin(k * x - faz); }
    // yayılma ekseni
    var a = P(-L / 2, 0, 0), b = P(L / 2 + 0.4, 0, 0);
    C.ok(ctx, a[0], a[1], b[0], b[1], R.gri, 1.5);
    C.yazi(ctx, "yayılma yönü", b[0] - 4, b[1] + 18, { boyut: 12, renk: R.soluk, hiza: "right" });
    // alan okları ve zarflar
    var N = 34;
    for (var i = 0; i <= N; i++) {
      var x = -L / 2 + L * i / N, sv = sinyal(x), o = P(x, 0, 0);
      var e = P(x, 0, A * sv), m = P(x, A * sv, 0);
      ctx.strokeStyle = "rgba(192,57,43,0.55)"; ctx.beginPath(); ctx.moveTo(o[0], o[1]); ctx.lineTo(e[0], e[1]); ctx.stroke();
      ctx.strokeStyle = "rgba(37,99,201,0.55)"; ctx.beginPath(); ctx.moveTo(o[0], o[1]); ctx.lineTo(m[0], m[1]); ctx.stroke();
    }
    ctx.lineWidth = 2.5;
    [[R.kirmizi, function (x) { return P(x, 0, A * sinyal(x)); }], [R.mavi, function (x) { return P(x, A * sinyal(x), 0); }]]
      .forEach(function (c) {
        ctx.strokeStyle = c[0]; ctx.beginPath();
        for (var j = 0; j <= 160; j++) { var q = c[1](-L / 2 + L * j / 160); if (j) ctx.lineTo(q[0], q[1]); else ctx.moveTo(q[0], q[1]); }
        ctx.stroke();
      });
    ctx.lineWidth = 1;
    // dalga boyu işareti (iki tepe arası)
    var lam = 2 * Math.PI / k, x0 = (faz + Math.PI / 2) / k;
    while (x0 > -L / 2 + lam) x0 -= lam;
    while (x0 < -L / 2) x0 += lam;
    if (x0 + lam <= L / 2) {
      var u = P(x0, 0, A + 0.25), v = P(x0 + lam, 0, A + 0.25);
      ctx.strokeStyle = R.soluk; ctx.beginPath(); ctx.moveTo(u[0], u[1]); ctx.lineTo(v[0], v[1]); ctx.stroke();
      C.yazi(ctx, "λ", (u[0] + v[0]) / 2, (u[1] + v[1]) / 2 - 6, { boyut: 14, kalin: true, renk: R.soluk, hiza: "center" });
    }
    C.yazi(ctx, "E", 14, H - 30, { boyut: 14, kalin: true, renk: R.kirmizi });
    C.yazi(ctx, "elektrik alan", 30, H - 30, { boyut: 12, renk: R.soluk });
    C.yazi(ctx, "B", 14, H - 12, { boyut: 14, kalin: true, renk: R.mavi });
    C.yazi(ctx, "manyetik alan", 30, H - 12, { boyut: 12, renk: R.soluk });
    C.yazi(ctx, "Değişen E, B'yi; değişen B, E'yi doğurur: dalga kendini taşır", W / 2, 22, { boyut: 15, kalin: true, hiza: "center" });
    okuma.textContent = "Frekans × " + C.sayi(f.deger(), 2) + " → dalga boyu × " + C.sayi(1 / f.deger(), 2) + "; yayılma hızı (c) değişmez.";
  }
  C.dongu(den, kap, function (dt) { faz += dt * HIZ * (2 * Math.PI * f.deger() / LAMBDA); ciz(); });
  t.yenidenCiz = ciz;
})();
