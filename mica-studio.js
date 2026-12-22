// Native details remain usable without JavaScript.
document.querySelectorAll(".mobile-nav").forEach(menu => {
  menu.addEventListener("click", event => {
    if (event.target.closest("a")) menu.open = false;
  });
  menu.addEventListener("keydown", event => {
    if (event.key === "Escape" && menu.open) {
      menu.open = false;
      menu.querySelector("summary").focus();
    }
  });
  document.addEventListener("click", event => {
    if (menu.open && !menu.contains(event.target)) menu.open = false;
  });
});

// Preserve links to the earlier interface gallery.
if ((location.pathname === "/" || location.pathname === "/index.html") && location.hash === "#design-studies") location.replace("v2/#design-studies");
