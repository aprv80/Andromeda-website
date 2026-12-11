'use strict';

const checklist = typeof document !== 'undefined' ? document.querySelector('[data-readiness-checklist]') : null;

if (checklist) {
  const boxes = [...checklist.querySelectorAll('input[type="checkbox"]')];
  const count = document.querySelector('#checklist-count');
  const meter = document.querySelector('#checklist-meter');
  const reset = document.querySelector('#checklist-reset');

  function updateProgress() {
    const complete = boxes.filter(box => box.checked).length;
    count.textContent = `${complete} of ${boxes.length} reviewed`;
    meter.value = complete;
    meter.max = boxes.length;
  }

  checklist.addEventListener('change', updateProgress);
  reset.addEventListener('click', () => {
    boxes.forEach(box => { box.checked = false; });
    updateProgress();
    checklist.querySelector('input').focus();
  });
  updateProgress();
}
