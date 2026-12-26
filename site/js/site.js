// Nav toggle + one scroll-reveal pattern. Content is fully visible with scripting off:
// the .js class scopes every hidden-by-default state.
document.documentElement.classList.add("js");

var toggle = document.querySelector(".nav-toggle");
var links = document.getElementById("nav-links");
if (toggle && links) {
  toggle.addEventListener("click", function () {
    var open = links.classList.toggle("open");
    toggle.setAttribute("aria-expanded", String(open));
  });
}

var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
var targets = document.querySelectorAll(".reveal");
if (reduced || !("IntersectionObserver" in window)) {
  targets.forEach(function (el) { el.classList.add("in"); });
} else {
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
    });
  }, { rootMargin: "0px 0px -10% 0px" });
  targets.forEach(function (el) { io.observe(el); });
}
