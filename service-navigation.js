// Highlight the section nearest the top of the reading area.
const serviceLinks = [...document.querySelectorAll('.service-detail-nav a')];
const sections = serviceLinks.map(link => document.getElementById(link.hash.slice(1)));
let pending = false;
function updateServiceNavigation() {
  pending = false;
  let active = 0;
  sections.forEach((section, index) => {
    if (section && section.getBoundingClientRect().top <= 160) active = index;
  });
  serviceLinks.forEach((link, index) => {
    if (index === active) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  });
}
window.addEventListener('scroll', () => {
  if (!pending) { pending = true; requestAnimationFrame(updateServiceNavigation); }
}, {passive:true});
updateServiceNavigation();
