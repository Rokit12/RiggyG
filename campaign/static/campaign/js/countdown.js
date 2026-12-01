(function () {
  var box = document.getElementById("count");
  if (!box) return;
  var target = new Date(box.dataset.target).getTime();
  if (isNaN(target)) return;
  var pad = function (n) { return String(n).padStart(2, "0"); };
  var set = function (id, v) { var el = document.getElementById(id); if (el) el.textContent = v; };
  function tick() {
    var d = Math.max(0, target - Date.now());
    var D = Math.floor(d / 864e5); d %= 864e5;
    var H = Math.floor(d / 36e5); d %= 36e5;
    var M = Math.floor(d / 6e4);
    var S = Math.floor((d % 6e4) / 1e3);
    set("cd", D); set("ch", pad(H)); set("cm", pad(M)); set("cs", pad(S)); set("fd", D);
  }
  tick();
  setInterval(tick, 1000);
})();

(function () {
var nav=document.querySelector('nav'),mb=document.getElementById('menu');
if(nav&&mb){
 var close=()=>{nav.classList.remove('open');mb.setAttribute('aria-expanded','false')};
 mb.addEventListener('click',()=>{var o=nav.classList.toggle('open');mb.setAttribute('aria-expanded',String(o))});
 nav.querySelectorAll('.links a').forEach(a=>a.addEventListener('click',close));
 document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
}
})();
