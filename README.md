<img src="https://github.com/geertmeersman/mobile_vikings/raw/main/custom_components/mobile_vikings/brand/dark_logo.png"
     alt="Mobile Vikings"
     align="right"
     style="width: 200px; margin-right: 10px;" />
<img src="https://github.com/geertmeersman/mobile_vikings/raw/main/custom_components/mobile_vikings/brand/jimmobile.png"
     alt="JIM Mobile"
     align="right"
     style="width: 60px; margin-right: 10px;" />

# Mobile Vikings & JIM Mobile for Home Assistant

A Home Assistant integration to monitor Mobile Vikings or JIM Mobile BE mobile phone subscription services.

## Features

- 👤 **Customer Info**: name and account details
- 💎 **Loyalty Points**: available, blocked, and pending points *(Mobile Vikings only)*
- 🧾 **Invoices**: paid, unpaid, and next expiration date *(Mobile Vikings only)*
- 📶 **Data Usage**: remaining data and percentage used, per-bundle sensors *(Mobile Vikings only)*
- 📞 **Voice Balance**: minutes usage details, per-bundle sensors
- 💬 **SMS Balance**: SMS usage details, per-bundle sensors *(Mobile Vikings only)*
- 💸 **Out of Bundle Costs** *(Mobile Vikings only)*
- 💳 **Credit Balance**
- 📋 **Subscription Product Information**
- 📱 **SIM Alias**
- 🌍 **RLAH (Roam Like At Home) Balance**: per-bundle RLAH data usage *(Mobile Vikings only)*
- ⚠️ **Usage Alert binary sensors** per bundle and subscription level *(Mobile Vikings only)*
- 🃏 Built-in Lovelace cards (auto-registered, no manual resource setup needed)

---

[![Maintainer](https://img.shields.io/badge/maintainer-Geert%20Meersman-green?style=for-the-badge&logo=github)](https://github.com/geertmeersman)
[![Buy me an Omer](https://img.shields.io/badge/Buy%20me%20an%20Omer-donate-yellow?style=for-the-badge&logo=buymeacoffee)](https://www.buymeacoffee.com/geertmeersman)

[![MIT License](https://img.shields.io/github/license/geertmeersman/mobile_vikings?style=flat-square)](https://github.com/geertmeersman/mobile_vikings/blob/master/LICENSE)
[![HACS Default](https://img.shields.io/badge/HACS-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/integration)

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg?style=flat-square)](https://my.home-assistant.io/redirect/hacs_repository/?owner=geertmeersman&repository=mobile_vikings&category=integration)

[![GitHub Issues](https://img.shields.io/github/issues/geertmeersman/mobile_vikings)](https://github.com/geertmeersman/mobile_vikings/issues)
[![Resolve Time](http://isitmaintained.com/badge/resolution/geertmeersman/mobile_vikings.svg)](http://isitmaintained.com/project/geertmeersman/mobile_vikings)
[![Open Issues](http://isitmaintained.com/badge/open/geertmeersman/mobile_vikings.svg)](http://isitmaintained.com/project/geertmeersman/mobile_vikings)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen.svg)](https://github.com/geertmeersman/mobile_vikings/pulls)

[![Validation Status](https://github.com/geertmeersman/mobile_vikings/actions/workflows/validate.yml/badge.svg)](https://github.com/geertmeersman/mobile_vikings/actions/workflows/validate.yml)
[![Python](https://img.shields.io/badge/Python-FFD43B?logo=python)](https://github.com/geertmeersman/mobile_vikings/search?l=python)
[![Latest Release](https://img.shields.io/github/v/release/geertmeersman/mobile_vikings?logo=github)](https://github.com/geertmeersman/mobile_vikings/releases)
[![Downloads (latest release)](https://img.shields.io/github/downloads/geertmeersman/mobile_vikings/latest/total)](https://github.com/geertmeersman/mobile_vikings/releases/latest)
[![Last Commit](https://img.shields.io/github/last-commit/geertmeersman/mobile_vikings)](https://github.com/geertmeersman/mobile_vikings/commits)

---

## Table of contents

- [Mobile Vikings & JIM Mobile for Home Assistant](#mobile-vikings--jim-mobile-for-home-assistant)
  - [Features](#features)
  - [Table of contents](#table-of-contents)
  - [Sensors](#sensors)
    - [Account Details](#account-details)
    - [Invoices](#invoices)
    - [Subscription Details](#subscription-details)
    - [Usage Alerts (Binary Sensors)](#usage-alerts-binary-sensors)
  - [Installation](#installation)
    - [Using the Home Assistant Marketplace (recommended)](#using-the-home-assistant-marketplace-recommended)
    - [Manual](#manual)
  - [Authentication](#authentication)
    - [Mobile Vikings](#mobile-vikings)
    - [JIM Mobile](#jim-mobile)
  - [Contributions](#contributions)
  - [Troubleshooting](#troubleshooting)
  - [Code origin](#code-origin)
  - [License](#license)

## Sensors

Support for Mobile Vikings (MV) or JIM Mobile (JM)

### Account Details

| Sensor Key | Description | Unit | Support |
| --- | --- | --- | --- |
| `customer_info` | Customer's first name | Text | MV & JM |
| `loyalty_points_available` | Available loyalty points | € | MV |
| `loyalty_points_blocked` | Blocked loyalty points | € | MV |
| `loyalty_points_pending` | Pending loyalty points | € | MV |

### Invoices

| Sensor Key | Description | Unit | Support |
| --- | --- | --- | --- |
| `paid_invoices` | Total paid invoices | Count | MV |
| `unpaid_invoices` | Unpaid invoices total amount | € | MV |
| `next_invoice_expiration` | Next invoice expiration date | Timestamp | MV |

### Subscription Details

Sensors marked as per-bundle are created once per bundle within a subscription.

| Sensor Key | Description | Scope | Unit | Support |
| --- | --- | --- | --- | --- |
| `data_balance` | Data usage percentage | Per bundle | % | MV |
| `data_remaining` | Data remaining | Per bundle | GB | MV |
| `remaining_days` | Days left in billing cycle | Per bundle | Days | MV & JM |
| `period_percentage` | Billing cycle usage percentage | Per bundle | % | MV & JM |
| `voice_balance` | Voice usage percentage | Per bundle | % | MV & JM |
| `sms_balance` | SMS usage percentage | Per bundle | % | MV |
| `rlah_balance` | RLAH data usage percentage | Per bundle | % | MV |
| `rlah_remaining` | RLAH remaining data | Per bundle | GB | MV |
| `out_of_bundle_cost` | Out-of-bundle cost | Subscription | € | MV & JM |
| `credit` | Available credit balance | Subscription | € | MV & JM |
| `product_info` | Subscription product details | Subscription | Text | MV & JM |
| `sim_alias` | SIM alias | Subscription | Text | MV & JM |

### Usage Alerts (Binary Sensors)

| Sensor Key | Description | Scope | Trigger condition | Support |
| --- | --- | --- | --- | --- |
| `data_usage_alert` | Data usage alert | Per bundle | Used % > period % + 20 | MV |
| `data_usage_alert_all` | Alert when all data bundles are over-used | Subscription | All bundles: used % > period % + 20 | MV |
| `voice_usage_alert` | Voice usage alert | Subscription | Any voice bundle: used % > period % + 20 | MV |
| `sms_usage_alert` | SMS usage alert | Subscription | Any SMS bundle: used % > period % + 20 | MV |
| `rlah_usage_alert` | RLAH usage alert | Per bundle | RLAH used % > 80 | MV |

## Installation

### Using the [Home Assistant Marketplace](https://www.home-assistant.io/integrations/marketplace/) (recommended)

**Click on this button:**

[![Open your Home Assistant instance and open the repository inside the Home Assistant Marketplace.](https://my.home-assistant.io/badges/hacs_repository.svg?style=flat-square)](https://my.home-assistant.io/redirect/hacs_repository/?owner=geertmeersman&repository=mobile_vikings&category=integration)

**or follow these steps:**

1. Simply search for `Mobile Vikings` in the Home Assistant Marketplace and install it easily.
2. Restart Home Assistant
3. Go to **Settings > Devices & Services > Integrations** and add `Mobile Vikings`.
4. Select your platform (Mobile Vikings or JIM Mobile) and choose your login method.

### Manual Installation

1. Copy the `custom_components/mobile_vikings` directory to `config/custom_components/mobile_vikings` in your Home Assistant setup.
2. Restart Home Assistant.
3. Follow steps 3 and 4 from the Marketplace installation.

---

## Authentication

### Mobile Vikings

Two login methods are supported:

#### OAuth2 / OpenID Connect (recommended)

Mobile Vikings supports OAuth2 with PKCE (authorization code flow). This is the recommended method as it:
- Supports **Multi-Factor Authentication (MFA / 2FA)**
- Does not require storing your password in Home Assistant
- Uses the official Mobile Vikings login page

During setup, choose **OAuth2** as the login method. You will be redirected to the Mobile Vikings login page in your browser. After logging in, you will be redirected back to Home Assistant automatically.

> **Note:** Your Home Assistant instance must be accessible externally and have an external URL configured under **Settings → System → Network**.

#### Password (legacy)

The legacy username/password login is still supported but is **deprecated** by Mobile Vikings and will be removed in the future. It does **not** support MFA.

You can switch between login methods at any time via **Settings → Devices & Services → Mobile Vikings → Configure → Switch login method**.

### JIM Mobile

JIM Mobile uses username/password authentication only. OAuth2 is not available for JIM Mobile.

---

## Contributions

Contributions are welcome! Please read the [Contribution Guidelines](CONTRIBUTING.md) before submitting a PR.

---

## Troubleshooting

→ Full troubleshooting guide: [docs/troubleshooting.md](docs/troubleshooting.md)

---

## Lovelace examples

![Mobile Vikings Card](https://github.com/geertmeersman/mobile_vikings/raw/main/images/lovelace/mobile-vikings-card.png)

```yaml
type: custom:mobile-vikings-card
msisdn: '32468123456'
name: ''
```

→ More examples: [docs/lovelace.md](docs/lovelace.md)

---

## Code origin

The code of this integration has been written by analysing the calls made by the Mobile Vikings and JIM Mobile website. The current version uses the MV API as documented here: [https://docs.api.unleashed.be/](https://docs.api.unleashed.be/)

🚨 **Disclaimer:** This project is not affiliated with Mobile Vikings or JIM Mobile.

---

## License

[MIT](LICENSE) © [Geert Meersman](https://github.com/geertmeersman)
