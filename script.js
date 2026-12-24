// Website telephone clicks only; this is separate from calls placed via an ad.
function gtag_report_conversion(url) {
    if (typeof window.gtag !== 'function' || !/^tel:/i.test(url || '')) return true;
    let navigated = false;
    let fallback;
    const continueCall = () => {
        if (navigated) return;
        navigated = true;
        window.clearTimeout(fallback);
        window.location.href = url;
    };
    // A blocked tag or a missing callback must never stop the call link working.
    fallback = window.setTimeout(continueCall, 800);
    try {
        window.gtag('event', 'conversion', {
            send_to: 'AW-18639339947/oFVHCJjmttMdEKuD97dF',
            event_callback: continueCall,
            event_timeout: 800
        });
        return false;
    } catch (error) {
        window.clearTimeout(fallback);
        return true;
    }
}

document.querySelectorAll('a[href^="tel:"]').forEach(link => {
    link.addEventListener('click', event => {
        if (event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        if (!gtag_report_conversion(link.href)) event.preventDefault();
    });
});

// Opening Microsoft Bookings is a booking start, not a confirmed appointment.
function reportBookingStart() {
    if (typeof window.gtag !== 'function') return;
    try {
        window.gtag('event', 'conversion', {
            send_to: 'AW-18639339947/khshCMPrudMdEKuD97dF'
        });
    } catch (error) {
        // Measurement must not interrupt the calendar or its new-tab fallback.
    }
}

document.querySelectorAll('a[href^="https://bookings.cloud.microsoft/book/"]').forEach(link => {
    link.addEventListener('click', event => {
        if (event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        reportBookingStart();
    });
});

const modal = document.querySelector('#modal');
const content = document.querySelector('#modal-content');
let previousFocus;
function openModal(html) { previousFocus = document.activeElement; content.innerHTML = html; modal.showModal(); }
function closeModal() { modal.close(); previousFocus?.focus(); }
modal.querySelector('.modal-close').addEventListener('click', closeModal);
modal.addEventListener('click', event => { if (event.target === modal) { const r = modal.getBoundingClientRect(); if (event.clientX < r.left || event.clientX > r.right || event.clientY < r.top || event.clientY > r.bottom) closeModal(); } });
document.querySelector('#year').textContent = new Date().getFullYear();
const menu = document.querySelector('.menu-toggle');
menu.addEventListener('click', () => { const open = document.querySelector('#navigation').classList.toggle('open'); menu.setAttribute('aria-expanded', open); menu.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation'); });
document.querySelectorAll('nav a').forEach(a => a.addEventListener('click', () => { document.querySelector('#navigation').classList.remove('open'); menu.setAttribute('aria-expanded', 'false'); menu.setAttribute('aria-label', 'Open navigation'); }));
const topics = { income: { title: 'A plan for your everyday freedom.', text: 'A retirement income conversation starts with the life you want to support. Consider everyday expenses, future experiences, healthcare needs, and the income sources available to you.', question: 'What would you like your retirement income to make possible?' }, investments: { title: 'Give your investments a direction.', text: 'Your time horizon, financial priorities, and comfort with uncertainty all help shape an investment strategy. Understanding those factors is a useful first step toward a portfolio with a clear purpose.', question: 'How do you balance your long-term goals with your need for stability?' }, legacy: { title: 'Connect your retirement decisions.', text: 'Tax-aware retirement planning may include Roth conversions, required minimum distributions, withdrawal sequencing, Social Security taxation, and Medicare IRMAA considerations. The firm does not prepare tax returns, render tax opinions, or provide legal advice.', question: 'Which retirement decisions would you like to review with your tax professional?' } };
document.querySelectorAll('[data-detail]').forEach(button => button.addEventListener('click', () => { if (button.dataset.detail === 'privacy') { openModal('<div class="eyebrow dark">YOUR PRIVACY</div><h2>A little clarity about your data.</h2><p>The website’s calculators, checklist, and risk questionnaire run in your browser. Your inputs and selections are not submitted to a server or added to a client record.</p><p>The Contact page offers Microsoft Forms and Microsoft Bookings. Opening a form or booking calendar connects your browser to Microsoft. Submitted contact details, messages and appointment information are processed by Microsoft and made available to the firm so we can respond to your inquiry or arrange your consultation. Please do not submit sensitive personal or financial information.</p><p>This site loads Google Fonts and Google Tag Manager. Depending on the tags configured in Tag Manager, providers may process technical and usage information and use cookies for analytics or advertising. Our planning-tool code does not send your financial inputs to the data layer. See the <a href="privacy-policy.html">Privacy Policy</a> for details. Brand imagery is served with this website. This notice describes the website only; contact the firm for its current client privacy notice.</p>'); return; } const topic = topics[button.dataset.detail]; openModal(`<div class="eyebrow dark">A CONNECTED PLAN</div><h2>${topic.title}</h2><p>${topic.text}</p><p><strong>${topic.question}</strong></p><button class="button modal-action" id="explore">Open the readiness checklist <span>↗</span></button>`); document.querySelector('#explore').addEventListener('click', showPlanner); }));
function showPlanner() { window.location.href = 'checklists.html'; }
document.querySelectorAll('[data-planner]').forEach(button => button.addEventListener('click', showPlanner));

document.querySelectorAll('[data-dialog-target]').forEach(contactTrigger => {
    const contactDialog = document.getElementById(contactTrigger.dataset.dialogTarget);
    if (!contactDialog || typeof contactDialog.showModal !== 'function') return;
    contactTrigger.addEventListener('click', event => {
        if (event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        const frame = contactDialog.querySelector('iframe');
        if (!frame.hasAttribute('src')) frame.src = frame.dataset.src;
        contactDialog.showModal();
    });
    contactDialog.querySelector('.modal-close').addEventListener('click', () => contactDialog.close());
    contactDialog.addEventListener('keydown', event => {
        if (event.key === 'Escape') {
            event.preventDefault();
            contactDialog.close();
        }
    });
    contactDialog.addEventListener('close', () => contactTrigger.focus());
    contactDialog.addEventListener('click', event => {
        if (event.target !== contactDialog) return;
        const rect = contactDialog.getBoundingClientRect();
        if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) contactDialog.close();
    });
});
