// Load the model library when a visitor requests 3D or changes specimens.
const modelButton = document.getElementById('load-dinosaur-viewer');
const specimenChoice = document.querySelector('[data-dinosaur-select]');
const modelStatus = document.getElementById('raptor-status');
let modelLoad;
function loadSpecimenModels() {
  if (!modelLoad) {
    if (modelButton) modelButton.disabled = true;
    if (modelStatus) modelStatus.textContent = 'Loading the 3D viewer.';
    modelLoad = import('./assets/dinosaur/dinosaur-models.js?v=20261115-raptor-fallback')
      .then(() => { modelButton?.remove(); })
      .catch(() => {
        modelLoad = undefined;
        if (modelButton) {
          modelButton.disabled = false;
          modelButton.textContent = 'Retry 3D viewer';
        }
        if (modelStatus) modelStatus.textContent = 'The 3D viewer could not load. Please try again.';
      });
  }
  return modelLoad;
}
modelButton?.addEventListener('click', loadSpecimenModels);
specimenChoice?.addEventListener('change', loadSpecimenModels);
