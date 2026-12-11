const MV_I18N = {
  nl: {
    data: 'Data',
    calling: 'Bellen',
    sms: 'SMS',
    remaining_days: 'Resterende dagen',
    subscription: 'Abonnement',
    next_invoice: 'Volgende factuur',
    unlimited: 'Onbeperkt',
    gb_remaining: 'GB resterend',
    days_remaining: 'dagen resterend',
    period_elapsed: 'periode verstreken',
    out_of_bundle: 'Buiten bundel',
    eu_roaming: 'EU roaming',
    active: 'Actief',
    inactive: 'Inactief',
    per_month: '/maand',
    min_used: 'min verbruikt',
    sms_used: 'SMS verbruikt',
    msisdn_label: 'Mobiele lijn (msisdn)',
    name_label: 'Naam (optioneel)',
    name_placeholder: 'bv. Max',
    navigate_label: 'Navigeer naar (tap)',
  },
  en: {
    data: 'Data',
    calling: 'Calling',
    sms: 'SMS',
    remaining_days: 'Remaining days',
    subscription: 'Subscription',
    next_invoice: 'Next invoice',
    unlimited: 'Unlimited',
    gb_remaining: 'GB remaining',
    days_remaining: 'days remaining',
    period_elapsed: 'period elapsed',
    out_of_bundle: 'Out of bundle',
    eu_roaming: 'EU roaming',
    active: 'Active',
    inactive: 'Inactive',
    per_month: '/month',
    min_used: 'min used',
    sms_used: 'SMS used',
    msisdn_label: 'Mobile line (msisdn)',
    name_label: 'Name (optional)',
    name_placeholder: 'e.g. Max',
    navigate_label: 'Navigate to (tap)',
  },
  fr: {
    data: 'Données',
    calling: 'Appels',
    sms: 'SMS',
    remaining_days: 'Jours restants',
    subscription: 'Abonnement',
    next_invoice: 'Prochaine facture',
    unlimited: 'Illimité',
    gb_remaining: 'Go restants',
    days_remaining: 'jours restants',
    period_elapsed: 'période écoulée',
    out_of_bundle: 'Hors forfait',
    eu_roaming: 'Itinérance UE',
    active: 'Actif',
    inactive: 'Inactif',
    per_month: '/mois',
    min_used: 'min utilisées',
    sms_used: 'SMS utilisés',
    msisdn_label: 'Ligne mobile (msisdn)',
    name_label: 'Nom (optionnel)',
    name_placeholder: 'ex. Max',
    navigate_label: 'Naviguer vers (tap)',
  },
};

function _t(hass, key) {
  const lang = (hass?.locale?.language || 'en').slice(0, 2).toLowerCase();
  return (MV_I18N[lang] || MV_I18N.en)[key] || MV_I18N.en[key] || key;
}

const STYLES = `
  ha-card {
    background: var(--card-background-color);
    color: var(--primary-text-color);
    font-family: var(--paper-font-body1_-_font-family);
    overflow: hidden;
    border-radius: var(--ha-card-border-radius, 12px);
  }
  .header {
    display: flex; align-items: center; gap: 12px;
    padding: 14px 16px;
    background: var(--card-background-color);
    border-bottom: 1px solid var(--divider-color);
    cursor: pointer;
  }
  .header-text { flex: 1; }
  .header-name { font-size: 1em; font-weight: 700; }
  .header-sub { font-size: 0.8em; color: var(--secondary-text-color); }
  .grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1px;
    background: var(--divider-color);
  }
  .tile {
    background: var(--card-background-color);
    padding: 14px 16px; cursor: pointer;
  }
  .tile:hover { filter: brightness(1.05); }
  .tile.full { grid-column: 1 / -1; }
  .tile-label {
    font-size: 0.7em; font-weight: 600; text-transform: uppercase;
    letter-spacing: 0.08em; color: var(--secondary-text-color);
    margin-bottom: 6px; display: flex; align-items: center; gap: 4px;
  }
  .tile-label ha-icon { --mdc-icon-size: 12px; }
  .tile-value { font-size: 1.3em; font-weight: 700; line-height: 1.2; }
  .tile-sub { font-size: 0.78em; color: var(--secondary-text-color); margin-top: 2px; }
  .progress-bg {
    height: 5px; border-radius: 3px;
    background: var(--divider-color);
    margin-top: 8px; overflow: hidden;
  }
  .progress-fill { height: 100%; border-radius: 3px; transition: width 0.4s ease; }
  .info-row {
    background: var(--card-background-color);
    grid-column: 1 / -1;
    display: flex; justify-content: space-between; align-items: center;
    padding: 10px 16px;
    border-top: 1px solid var(--divider-color);
  }
  .info-label { font-size: 0.75em; color: var(--secondary-text-color); display: flex; align-items: center; gap: 4px; }
  .info-label ha-icon { --mdc-icon-size: 12px; }
  .info-value { font-size: 0.85em; color: var(--secondary-text-color); }
  .badge {
    font-size: 0.7em; font-weight: 700; padding: 3px 9px;
    border-radius: 10px; letter-spacing: 0.05em;
  }
  .badge-active { background: var(--success-color-background, rgba(76,175,80,0.15)); color: var(--success-color, #4caf50); }
  .badge-inactive { background: var(--error-color-background, rgba(224,92,106,0.15)); color: var(--error-color, #e05c6a); }
  .bundle-tag {
    font-size: 0.65em; font-weight: 700; padding: 2px 6px;
    border-radius: 6px; margin-left: 5px; vertical-align: middle;
    background: var(--primary-color); color: var(--text-primary-color, #fff);
    opacity: 0.85;
  }
  .bundle-tag.loyalty { background: var(--warning-color, #e0956a); }
`;

function barColor(pct) {
  return pct >= 90 ? 'var(--error-color, #e05c6a)' : pct >= 75 ? 'var(--warning-color, #e0956a)' : 'var(--primary-color)';
}

function progressBar(pct) {
  return `<div class="progress-bg"><div class="progress-fill" style="width:${Math.min(pct, 100).toFixed(1)}%;background:${barColor(pct)};"></div></div>`;
}

function pctRow(sub, pct) {
  return `<div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:4px;">
    <div class="tile-sub">${sub}</div>
    <div style="font-size:0.75em;font-weight:700;color:${barColor(pct)};">${pct.toFixed(1)}%</div>
  </div>`;
}

function formatDate(iso) {
  if (!iso) return '—';
  return new Date(iso).toLocaleDateString('nl-BE', { day: '2-digit', month: '2-digit', year: 'numeric' });
}

class MobileVikingsCard extends HTMLElement {
  set hass(hass) {
    const old = this._hass;
    this._hass = hass;
    if (!old || this._hasChanged(old, hass)) this._render();
  }

  setConfig(config) {
    if (!config.msisdn) throw new Error('msisdn is required');
    this._config = config;
    this._render();
  }

  _hasChanged(old, hass) {
    const m = this._config?.msisdn;
    if (!m) return false;
    const prefix = `sensor.mobile_vikings_${m}_`;
    return Object.keys(hass.states).some(id =>
      id.startsWith(prefix) && old.states[id] !== hass.states[id]
    );
  }

  _s(key) {
    const e = this._hass.states[`sensor.mobile_vikings_${this._config.msisdn}_${key}`];
    return e ? e.state : null;
  }

  _a(key, attr) {
    const e = this._hass.states[`sensor.mobile_vikings_${this._config.msisdn}_${key}`];
    return e ? (e.attributes[attr] ?? null) : null;
  }

  _eid(key) { return `sensor.mobile_vikings_${this._config.msisdn}_${key}`; }

  _dataBundleTile(bundleKey) {
    const t = k => _t(this._hass, k);
    const pct = parseFloat(this._s(`${bundleKey}_used_percentage`)) || 0;
    const remainingGb = parseFloat(this._s(`${bundleKey}_data_remaining`)) ?? null;
    const remainingDays = this._s(`${bundleKey}_remaining_days`) || '—';
    const periodPct = parseFloat(this._s(`${bundleKey}_period_percentage`)) || 0;
    const unlimited = remainingGb === null && pct === 0;
    const category = bundleKey.replace('data_', '');
    const isLoyalty = category === 'loyalty';

    // total GB from remaining + used%
    let totalGb = '?';
    if (!unlimited && remainingGb !== null && pct > 0) {
      totalGb = (remainingGb / (1 - pct / 100)).toFixed(0);
    } else if (!unlimited && remainingGb !== null) {
      totalGb = this._a(`${bundleKey}_data_remaining`, 'total') ?? '?';
    }

    const rlahRemaining = parseFloat(this._s(`${bundleKey}_rlah_remaining`)) ?? null;
    const rlahPct = parseFloat(this._s(`${bundleKey}_rlah_used_percentage`)) || 0;
    const hasRlah = rlahRemaining !== null && parseFloat(this._a(`${bundleKey}_rlah_remaining`, 'rlah_total') ?? 0) > 0;

    const label = isLoyalty ? `${t('data')} <span class="bundle-tag loyalty">loyalty</span>` : t('data');

    return `
      <div class="tile full" data-entity="${this._eid(`${bundleKey}_used_percentage`)}">
        <div class="tile-label"><ha-icon icon="mdi:signal-4g"></ha-icon> ${label}</div>
        <div class="tile-value">
          ${unlimited
            ? `<span style="color:var(--primary-color)">∞</span> ${t('unlimited')}`
            : `${remainingGb !== null ? remainingGb.toFixed(2) : '—'} <small style="font-size:0.6em;color:var(--secondary-text-color)">GB</small> ${t('gb_remaining')}`}
        </div>
        ${!unlimited ? pctRow(`${remainingDays} ${t('days_remaining')} &bull; ${t('period_elapsed')} ${periodPct.toFixed(0)}%`, pct) + progressBar(pct) : ''}
        ${hasRlah ? `
          <div style="margin-top:10px;">
            <div class="tile-label"><ha-icon icon="mdi:earth"></ha-icon> ${t('eu_roaming')}</div>
            <div style="font-size:1em;font-weight:700;">${rlahRemaining.toFixed(2)} <small style="font-size:0.6em;color:var(--secondary-text-color)">GB resterend</small></div>
            ${pctRow('', rlahPct) + progressBar(rlahPct)}
          </div>` : ''}
      </div>`;
  }

  _render() {
    if (!this._hass || !this._config) return;
    const t = k => _t(this._hass, k);

    const msisdn = this._config.msisdn;
    const alias = this._s('sim_alias') || this._config.name || `+${msisdn}`;
    const name = this._config.name || alias;
    const product = this._a('product_info', 'descriptions')?.title || '—';
    const price = parseFloat(this._s('product_info')) || 0;
    const state = this._a('sim_alias', 'state') || '—';
    const nextBill = this._a('product_info', 'next_bill_run') || null;
    const outOfBundle = parseFloat(this._s('out_of_bundle_cost')) || 0;
    const isActive = state === 'enabled';

    const simEntityId = this._eid('sim_alias');
    const deviceId = this._hass.entities?.[simEntityId]?.device_id;
    const manufacturer = deviceId ? (this._hass.devices?.[deviceId]?.manufacturer || '') : '';
    const isJim = manufacturer.toLowerCase().includes('jim');
    const logoSrc = isJim ? '/mobile_vikings/jimmobile.png' : '/mobile_vikings/icon.png';

    // Detect all data bundle keys dynamically
    const dataBundleKeys = Object.keys(this._hass.states)
      .filter(id => id.match(new RegExp(`^sensor\\.mobile_vikings_${msisdn}_data_[^_]+_used_percentage$`)))
      .map(id => id.replace(`sensor.mobile_vikings_${msisdn}_`, '').replace('_used_percentage', ''));

    // Voice
    const voicePct = parseFloat(this._s('voice_default_used_percentage')) || 0;
    const voiceUnlimited = voicePct === 0 && this._s('voice_default_used_percentage') !== null;
    const voiceUsed = this._a('voice_default_used_percentage', 'used') ?? null;

    // SMS
    const smsPct = parseFloat(this._s('sms_default_used_percentage')) || 0;
    const smsUnlimited = smsPct === 0 && this._s('sms_default_used_percentage') !== null;
    const smsUsed = this._a('sms_default_used_percentage', 'used') ?? null;

    this.innerHTML = `
      <ha-card>
        <style>${STYLES}</style>
        <div style="display:flex;flex-direction:column;width:100%;">
        <div class="header" data-entity="${this._eid('sim_alias')}">
          <img src="${logoSrc}" style="height:32px;object-fit:contain;border-radius:4px;" alt="${manufacturer || 'Mobile Vikings'}" />
          <div class="header-text">
            <div class="header-name">${name}</div>
            <div class="header-sub">${manufacturer ? `${manufacturer} · ` : ''}${product}</div>
          </div>
          <span class="badge ${isActive ? 'badge-active' : 'badge-inactive'}">${isActive ? t('active') : t('inactive')}</span>
        </div>
        <div class="grid">

          ${dataBundleKeys.map(k => this._dataBundleTile(k)).join('')}

          ${this._s('voice_default_used_percentage') !== null ? `
          <div class="tile" data-entity="${this._eid('voice_default_used_percentage')}">
            <div class="tile-label"><ha-icon icon="mdi:phone"></ha-icon> ${t('calling')}</div>
            <div class="tile-value">
              ${voiceUnlimited
                ? `<span style="color:var(--primary-color)">∞</span> ${t('unlimited')}`
                : `${voicePct.toFixed(1)} <small style="font-size:0.6em;color:var(--secondary-text-color)">%</small>`}
            </div>
            ${voiceUsed !== null ? `<div class="tile-sub">${voiceUsed} ${t('min_used')}</div>` : ''}
          </div>` : ''}

          ${this._s('sms_default_used_percentage') !== null ? `
          <div class="tile" data-entity="${this._eid('sms_default_used_percentage')}">
            <div class="tile-label"><ha-icon icon="mdi:message-text"></ha-icon> ${t('sms')}</div>
            <div class="tile-value">
              ${smsUnlimited
                ? `<span style="color:var(--primary-color)">∞</span> ${t('unlimited')}`
                : `${smsPct.toFixed(1)} <small style="font-size:0.6em;color:var(--secondary-text-color)">%</small>`}
            </div>
            ${smsUsed !== null ? `<div class="tile-sub">${smsUsed} ${t('sms_used')}</div>` : ''}
          </div>` : ''}

          ${outOfBundle > 0 ? `
          <div class="tile full" data-entity="${this._eid('out_of_bundle_cost')}" style="background:var(--error-color-background,rgba(224,92,106,0.1));">
            <div class="tile-label"><ha-icon icon="mdi:cash-remove"></ha-icon> ${t('out_of_bundle')}</div>
            <div class="tile-value" style="color:var(--error-color,#e05c6a)">€${outOfBundle.toFixed(2)}</div>
          </div>` : ''}

          <div class="info-row" data-entity="${this._eid('product_info')}">
            <span class="info-label"><ha-icon icon="mdi:currency-eur"></ha-icon> ${t('subscription')}</span>
            <span class="info-value">€${price.toFixed(2)}${t('per_month')}</span>
          </div>
          ${nextBill ? `
          <div class="info-row" data-entity="${this._eid('product_info')}">
            <span class="info-label"><ha-icon icon="mdi:calendar-clock"></ha-icon> ${t('next_invoice')}</span>
            <span class="info-value">${formatDate(nextBill)}</span>
          </div>` : ''}

        </div>
        </div>
      </ha-card>`;

    this.querySelectorAll('[data-entity]').forEach(el => {
      el.addEventListener('click', () => {
        this.dispatchEvent(new CustomEvent('hass-more-info', {
          detail: { entityId: el.dataset.entity }, bubbles: true, composed: true,
        }));
      });
    });
  }

  getCardSize() { return 6; }

  static getConfigElement() { return document.createElement('mobile-vikings-card-editor'); }

  static getStubConfig(hass) {
    const msisdn = Object.keys(hass.states)
      .filter(e => e.match(/^sensor\.mobile_vikings_\d+_sim_alias$/))
      .map(e => e.replace(/^sensor\.mobile_vikings_(\d+)_sim_alias$/, '$1'))[0] || '';
    return { msisdn, name: '' };
  }
}

customElements.define('mobile-vikings-card', MobileVikingsCard);

class MobileVikingsCardEditor extends HTMLElement {
  set hass(hass) { this._hass = hass; this._tryRender(); }
  setConfig(config) { this._config = { ...config }; this._tryRender(); }

  _tryRender() {
    if (!this._hass || !this._config) return;
    if (!this._rendered) this._render(); else this._update();
  }

  _msisdns() {
    return Object.keys(this._hass.states)
      .filter(e => e.match(/^sensor\.mobile_vikings_\d+_sim_alias$/))
      .map(e => e.replace(/^sensor\.mobile_vikings_(\d+)_sim_alias$/, '$1'));
  }

  _fire(config) {
    this.dispatchEvent(new CustomEvent('config-changed', { detail: { config }, bubbles: true, composed: true }));
  }

  _update() {
    const sel = this.querySelector('#msisdn');
    const inp = this.querySelector('#name');
    if (sel && document.activeElement !== sel) sel.value = this._config.msisdn || '';
    if (inp && document.activeElement !== inp) inp.value = this._config.name || '';
  }

  _render() {
    this._rendered = true;
    const t = k => _t(this._hass, k);
    this.innerHTML = `
      <style>
        .editor { padding: 16px; display: flex; flex-direction: column; gap: 12px; }
        label { font-size: 0.85em; color: var(--secondary-text-color); margin-bottom: 2px; display: block; }
        select, input { width: 100%; padding: 8px 10px; border-radius: 6px; border: 1px solid var(--divider-color); background: var(--card-background-color); color: var(--primary-text-color); font-size: 0.95em; box-sizing: border-box; }
      </style>
      <div class="editor">
        <div>
          <label>${t('msisdn_label')}</label>
          <select id="msisdn">${this._msisdns().map(m => `<option value="${m}" ${this._config.msisdn === m ? 'selected' : ''}>${m}</option>`).join('')}</select>
        </div>
        <div>
          <label>${t('name_label')}</label>
          <input id="name" type="text" placeholder="${t('name_placeholder')}" value="${this._config.name || ''}" />
        </div>
      </div>`;
    this.querySelector('#msisdn').addEventListener('change', e => { this._config = { ...this._config, msisdn: e.target.value }; this._fire(this._config); });
    this.querySelector('#name').addEventListener('input', e => { this._config = { ...this._config, name: e.target.value }; this._fire(this._config); });
  }
}

customElements.define('mobile-vikings-card-editor', MobileVikingsCardEditor);

window.customCards = window.customCards || [];
if (!window.customCards.find(c => c.type === 'mobile-vikings-card')) window.customCards.push({ type: 'mobile-vikings-card', name: 'Mobile Vikings & JIM Mobile Card', description: 'Shows usage for a Mobile Vikings or JIM Mobile line.' });
class MobileVikingsChipCard extends HTMLElement {
  set hass(hass) {
    const old = this._hass;
    this._hass = hass;
    if (!old || this._hasChanged(old, hass)) this._render();
  }

  setConfig(config) {
    if (!config.msisdn) throw new Error('msisdn is required');
    this._config = config;
    this._render();
  }

  _hasChanged(old, hass) {
    const m = this._config?.msisdn;
    if (!m) return false;
    const prefix = `sensor.mobile_vikings_${m}_`;
    return Object.keys(hass.states).some(id =>
      id.startsWith(prefix) && old.states[id] !== hass.states[id]
    );
  }

  _s(key) {
    const e = this._hass.states[`sensor.mobile_vikings_${this._config.msisdn}_${key}`];
    return e ? e.state : null;
  }

  _eid(key) { return `sensor.mobile_vikings_${this._config.msisdn}_${key}`; }

  _moreInfo(entityId) {
    this.dispatchEvent(new CustomEvent('hass-more-info', { detail: { entityId }, bubbles: true, composed: true }));
  }

  _navigate(path) {
    history.pushState(null, '', path);
    this.dispatchEvent(new CustomEvent('location-changed', { bubbles: true, composed: true }));
  }

  _barColor(dataPct, periodPct) {
    if (dataPct >= 100) return 'var(--error-color, #e05c6a)';
    if (dataPct > periodPct) return 'var(--warning-color, #e0956a)';
    return 'var(--success-color, #4caf50)';
  }

  _bar(pct, color) {
    return `<div style="height:3px;border-radius:2px;background:var(--divider-color);margin-top:3px;overflow:hidden;">
      <div style="height:100%;border-radius:2px;background:${color};width:${Math.min(pct,100).toFixed(1)}%;transition:width 0.4s;"></div>
    </div>`;
  }

  _bundleRow(bundleKey) {
    const t = k => _t(this._hass, k);
    const isLoyalty = bundleKey === 'data_loyalty';
    const label = isLoyalty ? `${t('data')} <span style="font-size:0.75em;font-weight:700;padding:1px 4px;border-radius:3px;background:var(--warning-color,#e0956a);color:#fff;">loyalty</span>` : t('data');

    const dataPct = parseFloat(this._s(`${bundleKey}_used_percentage`)) || 0;
    const remainingGb = parseFloat(this._s(`${bundleKey}_data_remaining`));
    const isUnlimited = isNaN(remainingGb) && dataPct === 0;
    const remainingDays = this._s(`${bundleKey}_remaining_days`) || '—';
    const periodPct = parseFloat(this._s(`${bundleKey}_period_percentage`)) || 0;

    const dataColor = this._barColor(dataPct, periodPct);
    const periodColor = 'var(--primary-color)';

    return `
      <div style="margin-top:${isLoyalty ? '5px' : '0'};">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-size:0.68em;color:var(--secondary-text-color);">${label}</span>
          <span style="font-size:0.78em;font-weight:700;color:${dataColor};">
            ${isUnlimited ? t('unlimited') : `${isNaN(remainingGb) ? '—' : remainingGb.toFixed(1)} GB &bull; ${dataPct.toFixed(1)}%`}
          </span>
        </div>
        ${!isUnlimited ? this._bar(dataPct, dataColor) : ''}
        <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:3px;">
          <span style="font-size:0.68em;color:var(--secondary-text-color);">${t('remaining_days')}</span>
          <span style="font-size:0.78em;font-weight:700;color:${periodColor};">${remainingDays}d &bull; ${periodPct.toFixed(1)}%</span>
        </div>
        ${this._bar(periodPct, periodColor)}
      </div>`;
  }

  _render() {
    if (!this._hass || !this._config) return;
    const t = k => _t(this._hass, k);
    this.style.cssText = 'display:block !important;width:100% !important;';

    const msisdn = this._config.msisdn;

    const allBundleKeys = Object.keys(this._hass.states)
      .filter(id => id.match(new RegExp(`^sensor\\.mobile_vikings_${msisdn}_data_[^_]+_used_percentage$`)))
      .map(id => id.replace(`sensor.mobile_vikings_${msisdn}_`, '').replace('_used_percentage', ''))
      .sort((a, b) => a === 'data_default' ? -1 : b === 'data_default' ? 1 : a.localeCompare(b));

    // Filter: show only bundles < 100%, prefer bundles > 0% (actively in use)
    const under100 = allBundleKeys.filter(k => (parseFloat(this._s(`${k}_used_percentage`)) || 0) < 100);
    const active = under100.filter(k => (parseFloat(this._s(`${k}_used_percentage`)) || 0) > 0);
    const bundleKeys = active.length > 0 ? active : under100;

    const firstKey = bundleKeys[0] || 'data_default';

    const simEntityId = `sensor.mobile_vikings_${msisdn}_sim_alias`;
    const deviceId = this._hass.entities?.[simEntityId]?.device_id;
    const manufacturer = deviceId ? (this._hass.devices?.[deviceId]?.manufacturer || '') : '';
    const isJim = manufacturer.toLowerCase().includes('jim');
    const logoSrc = isJim ? '/mobile_vikings/jimmobile.png' : '/mobile_vikings/icon.png';

    this.innerHTML = `
      <ha-card style="cursor:pointer;">
        <style>
          ha-card {
            background: var(--card-background-color);
            border-radius: var(--ha-card-border-radius, 12px);
            overflow: hidden;
            padding: 10px 14px;
            display: flex;
            align-items: center;
            gap: 10px;
            width: 100%;
            box-sizing: border-box;
          }
          .logo { height: 28px; object-fit: contain; border-radius: 4px; flex-shrink: 0; align-self: flex-start; margin-top: 2px; }
          .info { flex: 1; min-width: 0; }
        </style>
        <img class="logo" src="${logoSrc}" alt="${manufacturer || 'Mobile Vikings'}" />
        <div class="info">
          ${bundleKeys.map(k => this._bundleRow(k)).join('')}
        </div>
      </ha-card>`;

    this.querySelector('ha-card').addEventListener('click', () => {
      if (this._config.navigate_to) this._navigate(this._config.navigate_to);
      else this._moreInfo(this._eid(`${firstKey}_used_percentage`));
    });
  }

  getCardSize() { return 1; }
  static getConfigElement() { return document.createElement('mobile-vikings-chip-card-editor'); }
  static getStubConfig(hass) {
    const msisdn = Object.keys(hass.states)
      .filter(e => e.match(/^sensor\.mobile_vikings_\d+_sim_alias$/))
      .map(e => e.replace(/^sensor\.mobile_vikings_(\d+)_sim_alias$/, '$1'))[0] || '';
    return { msisdn };
  }
}

customElements.define('mobile-vikings-chip-card', MobileVikingsChipCard);

class MobileVikingsChipCardEditor extends HTMLElement {
  set hass(hass) { this._hass = hass; this._tryRender(); }
  setConfig(config) { this._config = { ...config }; this._tryRender(); }
  _tryRender() { if (!this._hass || !this._config) return; if (!this._rendered) this._render(); }
  _fire(config) { this.dispatchEvent(new CustomEvent('config-changed', { detail: { config }, bubbles: true, composed: true })); }
  _msisdns() {
    return Object.keys(this._hass.states)
      .filter(e => e.match(/^sensor\.mobile_vikings_\d+_sim_alias$/))
      .map(e => e.replace(/^sensor\.mobile_vikings_(\d+)_sim_alias$/, '$1'));
  }
  _render() {
    this._rendered = true;
    const t = k => _t(this._hass, k);
    this.innerHTML = `
      <style>
        .editor { padding: 16px; display: flex; flex-direction: column; gap: 12px; }
        label { font-size: 0.85em; color: var(--secondary-text-color); margin-bottom: 2px; display: block; }
        select, input { width: 100%; padding: 8px 10px; border-radius: 6px; border: 1px solid var(--divider-color); background: var(--card-background-color); color: var(--primary-text-color); font-size: 0.95em; box-sizing: border-box; }
      </style>
      <div class="editor">
        <div><label>${t('msisdn_label')}</label>
          <select id="msisdn">${this._msisdns().map(m => `<option value="${m}" ${this._config.msisdn === m ? 'selected' : ''}>${m}</option>`).join('')}</select>
        </div>
        <div><label>${t('navigate_label')}</label>
          <ha-navigation-picker id="navigate_to"></ha-navigation-picker>
        </div>
      </div>`;
    this.querySelector('#msisdn').addEventListener('change', e => { this._config = { ...this._config, msisdn: e.target.value }; this._fire(this._config); });
    const navPicker = this.querySelector('#navigate_to');
    navPicker.value = this._config.navigate_to || '';
    navPicker.addEventListener('value-changed', e => { this._config = { ...this._config, navigate_to: e.detail.value }; this._fire(this._config); });
  }
}

customElements.define('mobile-vikings-chip-card-editor', MobileVikingsChipCardEditor);

if (!window.customCards.find(c => c.type === 'mobile-vikings-chip-card')) window.customCards.push({ type: 'mobile-vikings-chip-card', name: 'Mobile Vikings & JIM Mobile Chip Card', description: 'Compact Mobile Vikings or JIM Mobile data chip for the home screen.' });
