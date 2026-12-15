<!--
  THE ENGINEERING JOURNAL — profile README for github.com/mellinonauval
  Static journal assets: ./assets/journal (generated from source, type converted to paths)
  Screenshots:           ./assets/figures
  Development log:       built daily by .github/workflows/devlog.yml into the `output` branch
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/journal/cover-dark.svg" />
  <img src="./assets/journal/cover-light.svg" width="100%" alt="MELLINO NAUVAL. Building digital products. From interface to infrastructure. Full-stack developer, Malang, Indonesia." />
</picture>

**Full-stack developer in Malang, Indonesia.** React and Next.js on the front end, REST APIs in Go behind them.

[Portfolio ↗](https://mellino-portofolio.vercel.app/) &nbsp;·&nbsp; [LinkedIn ↗](https://www.linkedin.com/in/mellino-nauval-63955a14b/) &nbsp;·&nbsp; [Email ↗](mailto:mellino.nauval12@gmail.com) &nbsp;·&nbsp; [GitHub ↗](https://github.com/mellinonauval)

<sub>INDEX &nbsp; [01 About](#about) · [02 Currently building](#building) · [03 Selected projects](#projects) · [04 Technology](#technology) · [05 Development log](#devlog) · [06 Connect](#connect)</sub>

<br />

<a id="about"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/journal/section-01-about-dark.svg" />
  <img src="./assets/journal/section-01-about-light.svg" width="100%" alt="01 / About" />
</picture>

I build web products end to end: the interface people touch and the API and data underneath it. I started with production front ends for healthcare-education clients, then went through Hacktiv8's Back End Golang Night Bootcamp to work further down the stack. I care about clear interfaces, correct data, and code a teammate can pick up.

| **Based in** | Malang, Indonesia |
| :-- | :-- |
| **Focus** | Full-stack web: React / Next.js front ends, REST APIs in Go |
| **Work** | Freelance developer since Feb 2025. Client sites: [malangreproductivetc.id](https://malangreproductivetc.id/), [insanmedikatc.id](https://insanmedikatc.id/), [nextdoc.id](https://nextdoc.id/) |
| **Training** | Hacktiv8 Back End Golang Night Bootcamp (Honors), Jul–Nov 2026 |
| **Education** | S1 Building Engineering Education, Universitas Negeri Malang (in progress) |

<br />

<a id="building"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/journal/section-02-currently-building-dark.svg" />
  <img src="./assets/journal/section-02-currently-building-light.svg" width="100%" alt="02 / Currently building" />
</picture>

| Repository | Latest work | Last commit |
| :-- | :-- | :-- |
| [**tnbts-site**](https://github.com/mellinonauval/tnbts-site) — SIMAKSI booking prototype | Admin dashboard, daily quota on the home page, visitor login | 2026-12-05 |
| **mellino-portofolio** — personal portfolio (private repo) | Preloader redesign, About page improvements, performance pass | 2026-12-10 |

<sub>Taken from each repository's commit history as of Dec 2026. Most recent milestone: finished the Hacktiv8 Back End Golang Night Bootcamp in November 2026.</sub>

<br />

<a id="projects"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/journal/section-03-selected-projects-dark.svg" />
  <img src="./assets/journal/section-03-selected-projects-light.svg" width="100%" alt="03 / Selected projects" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/journal/project-01-wargapay-dark.svg" />
  <img src="./assets/journal/project-01-wargapay-light.svg" width="100%" alt="Project 01: WargaPay — team project, sandbox payments, Nov 2026" />
</picture>

**A neighbourhood (RT) finance app for dues, expenses, waste-collection services and cash-flow reports.**

| **Status** | Team project, 3 developers · payments run in Midtrans **sandbox** mode · landing page live |
| :-- | :-- |
| **My part** | The whole React front end (landing page, resident and admin dashboards, PDF reports). On the Go API: Midtrans Snap payments with webhook, transaction history and reports; expense cash flow; admin role management; database schema, seeder and endpoint integration tests. |
| **Stack** | Go · Echo · GORM · PostgreSQL (Supabase) · JWT · Midtrans · React · TypeScript · Tailwind CSS · Three.js · GSAP |
| **Source** | [wargapay-core](https://github.com/mellinonauval/wargapay-core) (API) · [wargapay-landing](https://github.com/mellinonauval/wargapay-landing) (web) |
| **Live** | [wargapay-landing-two.vercel.app](https://wargapay-landing-two.vercel.app) — the dashboards need the Go API running |

<a href="https://wargapay-landing-two.vercel.app"><img src="./assets/figures/fig-01-wargapay.jpg" width="100%" alt="Screenshot of the WargaPay landing page: a 3D globe behind the headline 'Kelola lingkungan disekitar.'" /></a>
<sub>FIG. 1 — Landing page with the Three.js globe hero.</sub>

<br /><br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/journal/project-02-simaksi-dark.svg" />
  <img src="./assets/journal/project-02-simaksi-light.svg" width="100%" alt="Project 02: SIMAKSI Portal — prototype, in progress, Dec 2026" />
</picture>

**A front-end prototype for booking SIMAKSI entry permits at Bromo Tengger Semeru National Park.**

| **Status** | Prototype, in progress · not an official park service · no back end: payment is simulated and data stays in the browser |
| :-- | :-- |
| **Built** | Visitor booking wizard checked against a daily quota, with group members · admin views for quota, pricing, refunds and reports · gate-officer QR ticket scanning · Indonesian and English |
| **Stack** | React · TypeScript · Vite · Tailwind CSS · MapLibre GL · GSAP · Lenis · html5-qrcode |
| **Source** | [tnbts-site](https://github.com/mellinonauval/tnbts-site) |
| **Live** | [tnbts-site.vercel.app](https://tnbts-site.vercel.app) |

<a href="https://tnbts-site.vercel.app"><img src="./assets/figures/fig-02-simaksi.jpg" width="100%" alt="Screenshot of the SIMAKSI portal home page: Mount Bromo caldera photo with the headline 'Menjaga Sakralitas Kaldera Purba Nusantara.'" /></a>
<sub>FIG. 2 — Home page with the visit planner.</sub>

<br /><br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/journal/project-03-gadget-marketplace-dark.svg" />
  <img src="./assets/journal/project-03-gadget-marketplace-light.svg" width="100%" alt="Project 03: Gadget Marketplace — portfolio project, runs locally, Oct 2026" />
</picture>

**A REST API for a gadget store with wallet top-ups, transactional checkout and AI recommendations.**

| **Status** | Solo portfolio project · runs locally, no public deployment |
| :-- | :-- |
| **Built** | JWT auth and wallet top-up · catalogue synced from DummyJSON, with a category filter · checkout in a database transaction that checks balance and stock before committing · Gemini recommendations from current stock · Mailjet invoice emails · Swagger docs · service unit tests with Testify |
| **Stack** | Go · Echo · GORM · PostgreSQL (Supabase) · Gemini API · Mailjet · Swagger · Testify |
| **Source** | [gadget-marketplace](https://github.com/mellinonauval/gadget-marketplace) |
| **Live** | — Swagger UI at `/swagger/index.html` when run locally |

```text
POST   /api/v1/users/register
POST   /api/v1/users/login
GET    /api/v1/users/profile          # JWT
POST   /api/v1/users/topup            # JWT
POST   /api/v1/products/sync          # pulls the catalogue from DummyJSON
GET    /api/v1/products?category=
GET    /api/v1/products/:id
POST   /api/v1/orders/checkout        # JWT · DB transaction
GET    /api/v1/orders/my-orders       # JWT
POST   /api/v1/ai/recommend           # JWT · Gemini
```
<sub>FIG. 3 — Route table, taken from <code>router/router.go</code>.</sub>

<br /><br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/journal/project-04-portfolio-dark.svg" />
  <img src="./assets/journal/project-04-portfolio-light.svg" width="100%" alt="Project 04: Personal Portfolio — live site, private repository, Dec 2026" />
</picture>

**An editorial portfolio site that presents my work as case studies, built with Next.js.**

| **Status** | Live site · solo · private repository · Dec 2026 |
| :-- | :-- |
| **Built** | Editorial single-page layout with Work, About, Capabilities and Contact sections · featured case studies with role, stack and live links · custom preloader · smooth scrolling and scroll-driven motion |
| **Stack** | Next.js 16 · React 19 · TypeScript · Tailwind CSS 4 · Framer Motion · GSAP · Lenis |
| **Source** | Private repository |
| **Live** | [mellino-portofolio.vercel.app](https://mellino-portofolio.vercel.app/) |

<a href="https://mellino-portofolio.vercel.app/"><img src="./assets/figures/fig-04-portfolio.jpg" width="100%" alt="Screenshot of the portfolio home page: the headline 'Building digital products that work beautifully.' in large black and red type on a paper-coloured background." /></a>
<sub>FIG. 4 — Home page hero.</sub>

<sub>ALSO IN THE ARCHIVE &nbsp; [porto-mel](https://porto-mel.vercel.app) previous 3D portfolio built with Three.js and React Three Fiber · [rivals.gg](https://github.com/mellinonauval/rivals.gg) game-stats concept with mock data · [arcana-ai](https://github.com/mellinonauval/arcana-ai) AI design-platform UI concept · digital invitations: [demo-undangan](https://demo-undangan.vercel.app), [invitation](https://weddinginvitation-chi.vercel.app), [jawa-theme](https://github.com/mellinonauval/jawa-theme) · [ladub-adventures](https://github.com/mellinonauval/ladub-adventures) travel site with an Express + MySQL back end</sub>

<br />

<a id="technology"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/journal/section-04-technology-dark.svg" />
  <img src="./assets/journal/section-04-technology-light.svg" width="100%" alt="04 / Technology" />
</picture>

| Layer | Technologies | Used in |
| :-- | :-- | :-- |
| **Frontend** | React · Next.js · TypeScript · JavaScript · Tailwind CSS · HTML · CSS · MapLibre GL | wargapay-landing, tnbts-site, personal portfolio, client sites |
| **Backend** | Go (Echo, GORM) · Node.js (Express) · REST · JWT · cron jobs | wargapay-core, gadget-marketplace, ladub-adventures |
| **Database** | PostgreSQL · Supabase · MySQL · SQLite | wargapay-core, gadget-marketplace, ladub-adventures |
| **Tools & infrastructure** | Git · GitHub · GitHub Actions · Vite · Vercel · Swagger / OpenAPI · Testify · Midtrans (sandbox) · Gemini API · Mailjet | across the projects above |
| **Motion & creative** | Three.js · React Three Fiber · GSAP · Framer Motion · Lenis | personal portfolio, porto-mel, wargapay-landing, rivals.gg, invitations |

<br />

<a id="devlog"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/journal/section-05-development-log-dark.svg" />
  <img src="./assets/journal/section-05-development-log-light.svg" width="100%" alt="05 / Development log" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mellinonauval/mellinonauval/output/devlog-dark.svg" />
  <img src="https://raw.githubusercontent.com/mellinonauval/mellinonauval/output/devlog-light.svg" width="100%" alt="Public GitHub activity for the last 12 months: contributions, commits, pull requests, public repositories and languages by code size. Generated daily from the GitHub GraphQL API." />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mellinonauval/mellinonauval/output/snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/mellinonauval/mellinonauval/output/snake-light.svg" width="100%" alt="Animated contribution graph: a snake eats the contribution squares of the past year." />
</picture>

<sub>Both images are rebuilt daily by <a href="./.github/workflows/devlog.yml">a GitHub Action</a> from public data. If they don't load, the full contribution calendar is on the <a href="https://github.com/mellinonauval">profile overview</a>.</sub>

<br />

<a id="connect"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/journal/section-06-connect-dark.svg" />
  <img src="./assets/journal/section-06-connect-light.svg" width="100%" alt="06 / Connect" />
</picture>

| **Portfolio** | [mellino-portofolio.vercel.app](https://mellino-portofolio.vercel.app/) |
| :-- | :-- |
| **LinkedIn** | [in/mellino-nauval-63955a14b](https://www.linkedin.com/in/mellino-nauval-63955a14b/) |
| **Email** | [mellino.nauval12@gmail.com](mailto:mellino.nauval12@gmail.com) |
| **GitHub** | [github.com/mellinonauval](https://github.com/mellinonauval) |

<sub>COLOPHON &nbsp; Set in Archivo and IBM Plex Mono · journal assets generated from source and converted to paths · rev. 2026.12</sub>
