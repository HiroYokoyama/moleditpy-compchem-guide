// Calculators of docs/CALCULATOR(_JP).md. Everything runs in the browser; nothing is sent.
(function () {
  "use strict";
  // CODATA 2022, SI units
  var h = 6.62607015e-34, c = 299792458, e = 1.602176634e-19, kB = 1.380649e-23, NA = 6.02214076e23;
  var Eh = 4.3597447222060e-18, a0 = 5.29177210544e-11, u = 1.66053906892e-27;
  var hbar = h / (2 * Math.PI), kcal = 4184 / NA, R = kB * NA / 4184; // R in kcal/(mol K)
  var atm = 101325;

  // size of each unit in SI; energies are per particle
  var UNITS = {
    energy: [["Eh (hartree, a.u.)", Eh], ["Ry", Eh / 2], ["eV", e], ["meV", e / 1e3], ["kcal/mol", kcal], ["kJ/mol", 1e3 / NA],
      ["cm⁻¹", h * c * 100], ["THz", h * 1e12], ["K", kB], ["J", 1], ["nm", h * c * 1e9, true]],
    length: [["bohr (a.u.)", a0], ["Å", 1e-10], ["nm", 1e-9], ["pm", 1e-12]],
    force: [["Eh/bohr (a.u.)", Eh / a0], ["Ry/bohr", Eh / 2 / a0], ["eV/Å", e / 1e-10], ["kcal/(mol Å)", kcal / 1e-10],
      ["kJ/(mol nm)", 1e3 / NA / 1e-9], ["nN", 1e-9]],
    hessian: [["Eh/bohr² (a.u.)", Eh / a0 / a0], ["mdyn/Å", 100], ["N/m", 1], ["eV/Å²", e / 1e-20], ["kcal/(mol Å²)", kcal / 1e-20]],
    pressure: [["Eh/bohr³ (a.u.)", Eh / Math.pow(a0, 3)], ["Ry/bohr³", Eh / 2 / Math.pow(a0, 3)], ["eV/Å³", e / 1e-30], ["GPa", 1e9],
      ["kbar", 1e8], ["bar", 1e5], ["atm", atm], ["Pa", 1]],
    dipole: [["e bohr (a.u.)", e * a0], ["D", 1e-21 / c], ["e Å", e * 1e-10], ["C m", 1]],
    polarizability: [["bohr³ (a.u.)", Math.pow(a0, 3)], ["Å³", 1e-30], ["nm³", 1e-27]],
    density: [["e/bohr³ (a.u.)", 1 / Math.pow(a0, 3)], ["e/Å³", 1e30], ["e/nm³", 1e27]],
    field: [["Eh/(e bohr) (a.u.)", Eh / e / a0], ["V/Å", 1e10], ["V/nm", 1e9], ["MV/cm", 1e8], ["V/m", 1]],
    time: [["a.u.", hbar / Eh], ["Ry a.u.", 2 * hbar / Eh], ["as", 1e-18], ["fs", 1e-15], ["ps", 1e-12]],
    mass: [["mₑ (a.u.)", 9.1093837139e-31], ["u (g/mol)", u], ["kg", 1]]
  };
  function toSI(x, unit) { return unit[2] ? unit[1] / x : x * unit[1]; }
  function fromSI(x, unit) { return unit[2] ? unit[1] / x : x / unit[1]; }
  function convert(kind, x, i, j) { return fromSI(toSI(x, UNITS[kind][i]), UNITS[kind][j]); }

  // free energies in kcal/mol
  function equilibrium(dG, T) { return Math.exp(-dG / (R * T)); }
  function fromK(K, T) { return -R * T * Math.log(K); }
  function rate(dG, T) { return kB * T / h * Math.exp(-dG / (R * T)); }
  function barrier(k, T) { return R * T * Math.log(kB * T / (h * k)); }
  function conformers(G, T) {
    var min = Math.min.apply(null, G), w = G.map(function (g) { return Math.exp(-(g - min) / (R * T)); });
    var Z = w.reduce(function (s, x) { return s + x; }, 0);
    return { p: w.map(function (x) { return x / Z; }), G: min - R * T * Math.log(Z) };
  }
  function atom(M, T) {
    var RT = R * T, q = Math.pow(2 * Math.PI * M * u * kB * T / (h * h), 1.5) * kB * T / atm;
    var TS = RT * (Math.log(q) + 2.5), G = 2.5 * RT - TS;
    return { H: 2.5 * RT, TS: TS, G: G, Gc: G + RT * Math.log(NA * kB * T / atm * 1000) };
  }
  if (typeof module !== "undefined") {
    module.exports = { UNITS: UNITS, convert: convert, equilibrium: equilibrium, fromK: fromK, rate: rate, barrier: barrier, conformers: conformers, atom: atom };
    return;
  }

  var ja = document.documentElement.lang === "ja";
  function t(j, en) { return ja ? j : en; }
  var KINDS = { energy: t("エネルギー・波長", "Energy, wavelength"), length: t("長さ", "Length"), force: t("力", "Force"),
    hessian: t("力の定数", "Force constant"), pressure: t("圧力・応力", "Pressure, stress"), dipole: t("双極子モーメント", "Dipole moment"),
    polarizability: t("分極率（体積）", "Polarizability volume"), density: t("電子密度", "Electron density"), field: t("電場", "Electric field"),
    time: t("時間", "Time"), mass: t("質量", "Mass") };

  // "1.5", "1e-3", "−3" and full-width digits; NaN for anything else
  function num(s) {
    s = s.normalize("NFKC").replace(/[−–]/g, "-").trim();
    return s === "" ? NaN : Number(s);
  }
  function show(x, digits) {
    if (digits && isFinite(x)) x = Number(x.toPrecision(digits));
    if (!isFinite(x)) return "–";
    if (x === 0) return "0";
    var a = Math.abs(x), s = a >= 1e7 || a < 1e-4 ? x.toExponential(digits ? digits - 1 : 5) : String(Number(x.toPrecision(7)));
    var m = s.split("e");
    return (m[0].replace("-", "−")) + (m[1] ? " × 10<sup>" + m[1].replace("+", "").replace("-", "−") + "</sup>" : "");
  }
  function fix(x, n) { return isFinite(x) ? x.toFixed(n).replace("-", "−") : "–"; }

  var count = 0;
  function field(box, label, value, options) {
    var id = "calc-" + (++count), l = document.createElement("label"), el;
    l.htmlFor = id; l.innerHTML = label;
    if (options) {
      el = document.createElement("select");
      options.forEach(function (o, i) { el.add(new Option(o[1], o[0], false, o[0] === value)); });
    } else {
      el = document.createElement("input"); el.type = "text"; el.inputMode = "text"; el.autocomplete = "off"; el.value = value;
    }
    el.id = id;
    var d = document.createElement("div"); d.className = "calc-field"; d.appendChild(l); d.appendChild(el); box.appendChild(d);
    return el;
  }
  function calculator(name, build) {
    var root = document.getElementById(name); if (!root) return;
    root.className = "calc"; root.innerHTML = "";
    var inputs = document.createElement("div"); inputs.className = "calc-inputs";
    var out = document.createElement("div"); out.setAttribute("aria-live", "polite");
    root.appendChild(inputs); root.appendChild(out);
    var update = build(inputs), run = function () { out.innerHTML = update() || "<p>" + t("数値を入れてください。", "Enter a number.") + "</p>"; };
    inputs.addEventListener("input", run); inputs.addEventListener("change", run); run();
  }
  function table(rows) {
    return "<table><tbody>" + rows.map(function (r) { return "<tr><td>" + r[0] + "</td><td style=\"text-align:right\">" + r[1] + "</td></tr>"; }).join("") + "</tbody></table>";
  }
  var temperature = t("温度（K）", "Temperature (K)");
  var UNIT = [["1", "kcal/mol"], ["4.184", "kJ/mol"]];

  calculator("calc-units", function (box) {
    var kind = field(box, t("量", "Quantity"), "energy", Object.keys(KINDS).map(function (k) { return [k, KINDS[k]]; }));
    var value = field(box, t("値", "Value"), "1");
    var unit = field(box, t("単位", "Unit"), "0", [["0", ""]]);
    function fill() {
      unit.innerHTML = "";
      UNITS[kind.value].forEach(function (x, i) { unit.add(new Option(x[0], i)); });
    }
    fill(); kind.addEventListener("input", fill);
    return function () {
      var x = num(value.value), i = Number(unit.value);
      if (isNaN(x) || (x <= 0 && UNITS[kind.value][i][2])) return "";
      return table(UNITS[kind.value].map(function (un, j) {
        return [un[0], un[2] && x <= 0 ? "–" : show(i === j ? x : convert(kind.value, x, i, j))];
      }));
    };
  });
  calculator("calc-equilibrium", function (box) {
    var from = field(box, t("入力する量", "Given"), "G", [["G", "ΔG° (kcal/mol)"], ["J", "ΔG° (kJ/mol)"], ["K", "K"]]);
    var value = field(box, t("値", "Value"), "-3"), T = field(box, temperature, "298.15");
    return function () {
      var x = num(value.value), t0 = num(T.value);
      if (isNaN(x) || !(t0 > 0) || (from.value === "K" && x <= 0)) return "";
      var G = from.value === "K" ? fromK(x, t0) : from.value === "J" ? x / 4.184 : x;
      return table([["Δ<em>G</em>°", fix(G, 2) + " kcal/mol = " + fix(G * 4.184, 2) + " kJ/mol"], ["<em>K</em>", show(equilibrium(G, t0), 3)],
        ["log<sub>10</sub> <em>K</em>", fix(-G / (R * t0 * Math.LN10), 2)]]);
    };
  });
  calculator("calc-rate", function (box) {
    var from = field(box, t("入力する量", "Given"), "G", [["G", "ΔG‡ (kcal/mol)"], ["J", "ΔG‡ (kJ/mol)"], ["k", "k (s⁻¹)"], ["t", t("半減期（秒）", "Half-life (s)")]]);
    var value = field(box, t("値", "Value"), "22.5"), T = field(box, temperature, "298.15");
    return function () {
      var x = num(value.value), t0 = num(T.value), f = from.value;
      if (isNaN(x) || !(t0 > 0) || ((f === "k" || f === "t") && x <= 0)) return "";
      var G = f === "k" ? barrier(x, t0) : f === "t" ? barrier(Math.LN2 / x, t0) : f === "J" ? x / 4.184 : x;
      var k = rate(G, t0), s = Math.LN2 / k;
      return table([["Δ<em>G</em><sup>‡</sup>", fix(G, 2) + " kcal/mol = " + fix(G * 4.184, 2) + " kJ/mol"], ["<em>k</em>", show(k, 3) + " s⁻¹"],
        [t("半減期", "Half-life"), show(s, 3) + t(" 秒", " s") + (s >= 60 && s < 3.15576e9 ? " = " + (s < 3600 ? show(Number((s / 60).toPrecision(3))) + t(" 分", " min")
          : s < 86400 ? show(Number((s / 3600).toPrecision(3))) + t(" 時間", " h") : show(Number((s / 86400).toPrecision(3))) + t(" 日", " days")) : "")]]);
    };
  });
  calculator("calc-selectivity", function (box) {
    var value = field(box, "ΔΔ<em>G</em><sup>‡</sup>", "1"), unit = field(box, t("単位", "Unit"), "1", UNIT), T = field(box, temperature, "298.15");
    return function () {
      var x = num(value.value) / Number(unit.value), t0 = num(T.value);
      if (isNaN(x) || !(t0 > 0)) return "";
      var y = x / (R * t0), a = 1 / (1 + Math.exp(-y));
      return table([[t("比 A : B", "Ratio A : B"), y < 0 ? "1 : " + show(Number(Math.exp(-y).toPrecision(3))) : show(Number(Math.exp(y).toPrecision(3))) + " : 1"],
        [t("割合 A : B", "Share A : B"), fix(100 * a, 1) + " % : " + fix(100 - 100 * a, 1) + " %"],
        [t("鏡像体過剰率", "Enantiomeric excess"), fix(100 * Math.abs(Math.tanh(y / 2)), 1) + " %"]]);
    };
  });
  calculator("calc-conformers", function (box) {
    var value = field(box, t("各配座の <em>G</em>（空白かカンマで区切る）", "<em>G</em> of each conformer (separated by spaces or commas)"), "0 0.5 1.0");
    value.parentNode.classList.add("calc-wide");
    var unit = field(box, t("単位", "Unit"), "1", UNIT.concat([[String(1 / (Eh / kcal)), "Eh"]])), T = field(box, temperature, "298.15");
    return function () {
      var G = value.value.normalize("NFKC").split(/[\s,、;]+/).filter(Boolean).map(function (s) { return num(s) / Number(unit.value); }), t0 = num(T.value);
      if (!G.length || G.some(isNaN) || !(t0 > 0)) return "";
      var r = conformers(G, t0), min = Math.min.apply(null, G);
      return "<table><thead><tr><th>" + t("配座", "Conformer") + "</th><th>" + t("相対 <em>G</em>（kcal/mol）", "Relative <em>G</em> (kcal/mol)") + "</th><th>" + t("存在比", "Population") + "</th></tr></thead><tbody>" +
        G.map(function (g, i) { return "<tr><td>" + (i + 1) + "</td><td>" + fix(g - min, 2) + "</td><td>" + fix(100 * r.p[i], 1) + "&nbsp;%</td></tr>"; }).join("") + "</tbody></table><p>" +
        t("配座全体の <em>G</em> は、最も安定な配座より " + fix(min - r.G, 2) + " kcal/mol 低くなります。", "The <em>G</em> of the whole set is " + fix(min - r.G, 2) + " kcal/mol below the most stable conformer.") + "</p>";
    };
  });
  calculator("calc-atom", function (box) {
    var M = field(box, t("モル質量（g/mol）", "Molar mass (g/mol)"), "1.007276"), T = field(box, temperature, "298.15");
    return function () {
      var m = num(M.value), t0 = num(T.value);
      if (!(m > 0) || !(t0 > 0)) return "";
      var r = atom(m, t0);
      return table([["<em>H</em> − <em>E</em>", fix(r.H, 2) + " kcal/mol"], ["<em>TS</em>", fix(r.TS, 2) + " kcal/mol"],
        ["<em>G</em> − <em>E</em>" + t("（1 atm）", " (1 atm)"), fix(r.G, 2) + " kcal/mol = " + fix(r.G * kcal / Eh, 6) + " Eh"],
        ["<em>G</em> − <em>E</em>" + t("（1 mol/L）", " (1 mol/L)"), fix(r.Gc, 2) + " kcal/mol = " + fix(r.Gc * kcal / Eh, 6) + " Eh"]]);
    };
  });
})();
