'use strict';

const riskForm = typeof document !== 'undefined' ? document.querySelector('#risk-questionnaire') : null;

const riskProfiles = [
  { min: 5, max: 8, name: 'Conservative', text: 'You appear to place a high priority on limiting losses and maintaining stability, even when that may reduce long-term growth potential.' },
  { min: 9, max: 12, name: 'Moderately conservative', text: 'You appear to prefer a cautious balance, accepting limited market fluctuation while keeping stability as a central concern.' },
  { min: 13, max: 17, name: 'Balanced', text: 'You appear willing and able to accept a moderate level of market fluctuation in pursuit of long-term growth.' },
  { min: 18, max: 21, name: 'Growth-oriented', text: 'You appear comfortable accepting meaningful market declines in pursuit of higher long-term growth potential.' },
  { min: 22, max: 25, name: 'Aggressive', text: 'You appear comfortable with substantial market fluctuation and prioritize long-term growth, provided your financial capacity supports that level of risk.' },
];

function classifyRisk(scores) {
  const total = scores.reduce((sum, score) => sum + score, 0);
  const profile = riskProfiles.find(item => total >= item.min && total <= item.max);
  return { total, profile, limitedCapacity: scores[3] <= 2 };
}

if (riskForm) {
  const result = document.querySelector('#risk-result');
  const reset = document.querySelector('#risk-reset');

  riskForm.addEventListener('submit', event => {
    event.preventDefault();
    if (!riskForm.reportValidity()) return;

    const data = new FormData(riskForm);
    const scores = ['time', 'decline', 'loss', 'capacity', 'priority'].map(name => Number(data.get(name)));
    if (scores.some(score => !Number.isFinite(score))) return;

    const { total, profile, limitedCapacity } = classifyRisk(scores);
    const capacityNote = limitedCapacity
      ? '<p class="risk-flag"><strong>Capacity note:</strong> Your answer about near-term withdrawals and reserves suggests limited capacity for investment losses. That constraint may call for a more cautious approach than the overall score alone indicates.</p>'
      : '';

    result.innerHTML = `
      <p class="result-label">Preliminary risk profile</p>
      <strong class="result-number">${profile.name}</strong>
      <p class="risk-score">Score: ${total} out of 25</p>
      <p>${profile.text}</p>
      ${capacityNote}
      <p>This result describes your responses today. It does not recommend an asset allocation or investment product.</p>
      <a class="button cream" href="contact.html">Discuss your full situation <span>↗</span></a>`;
    result.focus();
  });

  reset.addEventListener('click', () => {
    riskForm.reset();
    result.innerHTML = '<p>Answer all five questions to see a preliminary risk profile.</p>';
    riskForm.querySelector('input').focus();
  });
}
