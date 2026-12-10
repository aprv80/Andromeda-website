'use strict';

// Educational illustrations. No input is stored or sent to the firm.
function savingsAtAge(currentAge, retirementAge, balance, monthly, annualRealPercent) {
  const months = (retirementAge - currentAge) * 12;
  const monthlyRate = Math.expm1(Math.log1p(annualRealPercent / 100) / 12);
  const growth = Math.exp(months * Math.log1p(monthlyRate));
  const contributionFactor = monthlyRate === 0 ? months : (growth - 1) / monthlyRate;
  return balance * growth + monthly * contributionFactor;
}

function retirementTiming(age, firstAge, laterAge, savings, monthly, goal, annualRealPercent) {
  const outcome = retirementAge => {
    const balance = savingsAtAge(age, retirementAge, savings, monthly, annualRealPercent);
    const monthlyIllustration = balance * 0.04 / 12;
    return { age: retirementAge, balance, monthlyIllustration, gap: goal - monthlyIllustration };
  };
  return [outcome(firstAge), outcome(laterAge)];
}

function illustrativeGoalAge(age, savings, monthly, goal, annualRealPercent) {
  for (let retirementAge = age + 1; retirementAge <= 100; retirementAge += 1) {
    if (savingsAtAge(age, retirementAge, savings, monthly, annualRealPercent) * 0.04 / 12 >= goal) {
      return retirementAge;
    }
  }
  return null;
}

function spendingGap(spendingToday, years, inflationPercent, socialSecurity, pension, otherIncome) {
  const futureSpending = spendingToday * Math.pow(1 + inflationPercent / 100, years);
  const futureIncome = socialSecurity + pension + otherIncome;
  return { futureSpending, futureIncome, gap: futureSpending - futureIncome };
}

function rothComparison(age, retirementAge, budget, annualPercent, currentTax, retirementTax) {
  const years = retirementAge - age;
  const rate = annualPercent / 100;
  const factor = rate === 0 ? years : Math.expm1(years * Math.log1p(rate)) / rate;
  const traditionalBeforeTax = budget * factor;
  const traditionalFutureTax = traditionalBeforeTax * retirementTax / 100;
  return {
    traditionalBeforeTax,
    traditionalFutureTax,
    traditional: traditionalBeforeTax - traditionalFutureTax,
    roth: budget * (1 - currentTax / 100) * factor
  };
}

if (typeof document !== 'undefined') {
  const currency = value => new Intl.NumberFormat('en-US', {
    style: 'currency', currency: 'USD', maximumFractionDigits: 0
  }).format(value);
  const gapText = gap => gap > 0 ? `Illustrative shortfall: ${currency(gap)}/month` :
    gap < 0 ? `Illustrative margin: ${currency(-gap)}/month` : 'Matches the monthly goal in this illustration';

  document.querySelectorAll('[data-calculator]').forEach(form => {
    const kind = form.dataset.calculator;
    const result = document.getElementById(kind + '-result');
    const error = document.getElementById(kind + '-error');

    form.addEventListener('input', () => {
      result.innerHTML = '<p>Inputs changed. Select the button to update your illustration.</p>';
      error.textContent = '';
    });

    form.addEventListener('submit', event => {
      event.preventDefault();
      if (!form.reportValidity()) return;
      const values = [...form.querySelectorAll('input')].map(input => input.valueAsNumber);
      if (!values.every(Number.isFinite)) {
        error.textContent = 'Enter a valid number in every field.';
        return;
      }
      error.textContent = '';

      if (kind === 'retirement-timing') {
        const [age, firstAge, laterAge] = values;
        if (!(age < firstAge && firstAge < laterAge)) {
          error.textContent = 'Choose two retirement ages after your current age, with the second age later than the first.';
          return;
        }
        const [first, later] = retirementTiming(...values);
        const goalAge = illustrativeGoalAge(age, values[3], values[4], values[5], values[6]);
        const outcome = item => `<div class="timing-outcome"><h3>Retire at ${item.age}</h3><strong>${gapText(item.gap)}</strong><dl><div><dt>Projected savings</dt><dd>${currency(item.balance)}</dd></div><div><dt>4% annual comparison, monthly</dt><dd>${currency(item.monthlyIllustration)}</dd></div></dl></div>`;
        result.innerHTML = `<p class="result-label">Illustrative 4% goal benchmark</p><strong class="result-number">${goalAge === null ? 'Not reached by age 100' : `Age ${goalAge}`}</strong><p>${goalAge === null ? 'The comparison amount does not reach your monthly goal by age 100 under these inputs.' : `At age ${goalAge}, the 4% comparison amount first reaches your ${currency(values[5])} monthly goal under these inputs.`} This is not a determination that you can retire then.</p><p class="result-label">Compare the ages you entered</p><div class="timing-results">${outcome(first)}${outcome(later)}</div><p>Amounts are in today's dollars, before taxes and fees. The ages in the two boxes are your inputs; the benchmark age above is calculated. The 4% comparison does not show how long savings would last.</p>`;
      } else if (kind === 'spending-gap') {
        const projection = spendingGap(...values);
        const label = projection.gap > 0 ? 'Estimated monthly spending gap' : projection.gap < 0 ? 'Estimated monthly surplus' : 'No monthly gap in this illustration';
        result.innerHTML = `<p class="result-label">${label}</p><strong class="result-number">${currency(Math.abs(projection.gap))}</strong><dl><div><dt>Monthly spending in that year</dt><dd>${currency(projection.futureSpending)}</dd></div><div><dt>Entered monthly income</dt><dd>${currency(projection.futureIncome)}</dd></div><div><dt>Annual ${projection.gap < 0 ? 'surplus' : 'gap'}</dt><dd>${currency(Math.abs(projection.gap) * 12)}</dd></div></dl><p>All amounts shown are future-year dollars. This does not determine a sustainable withdrawal amount or calculate taxes.</p>`;
      } else if (kind === 'roth-vs-traditional') {
        if (values[1] <= values[0]) {
          error.textContent = 'Retirement age must be greater than current age.';
          return;
        }
        const comparison = rothComparison(...values);
        result.innerHTML = `<p class="result-label">Illustrative comparison at age ${values[1]}</p><dl><div><dt>Traditional before future tax</dt><dd>${currency(comparison.traditionalBeforeTax)}</dd></div><div><dt>Estimated future tax on Traditional (${values[5]}%)</dt><dd>${currency(comparison.traditionalFutureTax)}</dd></div><div><dt>Traditional after future tax</dt><dd>${currency(comparison.traditional)}</dd></div><div><dt>Roth after tax (qualified withdrawals)</dt><dd>${currency(comparison.roth)}</dd></div><div><dt>Annual pre-tax budget</dt><dd>${currency(values[2])}</dd></div><div><dt>Annual Roth contribution after current tax</dt><dd>${currency(values[2] * (1 - values[4] / 100))}</dd></div></dl><p>Future tax applies your entered withdrawal tax rate to the entire projected Traditional balance and is already deducted from its after-tax value. Equal pre-tax budgets; year-end contributions. Eligibility and contribution limits are not evaluated.</p>`;
      }
    });
  });
}
