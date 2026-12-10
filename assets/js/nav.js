// Phone menu: close the details menu after a link is chosen, on Escape, or on a click outside.
(function () {
  var menu = document.querySelector(".menu");
  if (!menu) return;
  var btn = menu.querySelector("summary");
  function sync() { btn.setAttribute("aria-label", menu.open ? "Close menu" : "Open menu"); btn.setAttribute("aria-expanded", menu.open ? "true" : "false"); }
  menu.addEventListener("toggle", sync);
  menu.addEventListener("click", function (e) { if (e.target.closest("a")) menu.open = false; });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu.open) { menu.open = false; btn.focus(); } });
  document.addEventListener("click", function (e) { if (menu.open && !menu.contains(e.target)) menu.open = false; });
  sync();
})();
