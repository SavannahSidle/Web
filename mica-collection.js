const filters = document.querySelectorAll('[data-filter]');
const studies = document.querySelectorAll('.collection-card');
const status = document.querySelector('#filter-status');
function selectContext(context) {
  let count = 0;
  studies.forEach(study => {
    const visible = context === 'all' || study.dataset.category === context;
    study.hidden = !visible;
    if (visible) count++;
  });
  filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === context)));
  if (status) status.textContent = `Showing ${count} studies.`;
}
filters.forEach(button => button.addEventListener('click', () => selectContext(button.dataset.filter)));
selectContext('all');
