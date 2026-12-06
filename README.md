<div align="center">

  <!-- Self-Hosted Animated Terminal Hero Banner (Auto-Synced Daily via GitHub Actions) -->
  <a href="https://github.com/krushannagori">
    <img src="./assets/header-terminal.svg" alt="Krishna Nagori — Software Engineer" width="100%" />
  </a>

  <br/>

  <!-- Dynamic Typing Role Subtitle -->
  <a href="https://github.com/krushannagori">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=19&pause=1100&color=38BDF8&center=true&vCenter=true&width=640&lines=Java+21+%26+Spring+Boot+Microservices+Engineer;Designing+Cloud-Native+Systems+on+AWS;Building+Real-Time+WebSocket+%26+React+Platforms;Crafting+Zero-Trust+%26+AI-Powered+Backend+Tools" alt="Typing SVG" />
  </a>

  <!-- Interactive Launchpad Badges -->
  <p align="center">
    <a href="https://my-portfolio-plum-seven-36.vercel.app" target="_blank">
      <img src="https://img.shields.io/badge/Live_Portfolio-0F172A?style=for-the-badge&logo=vercel&logoColor=38BDF8" alt="Portfolio"/>
    </a>
    <a href="https://www.linkedin.com/in/krishna-nagori" target="_blank">
      <img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/>
    </a>
    <a href="mailto:krishnanagori.pvt@gmail.com" target="_blank">
      <img src="https://img.shields.io/badge/Email_Me-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/>
    </a>
    <a href="https://github.com/krushannagori/krushannagori/issues/new?template=guestbook.yml&title=Guestbook%3A+Hello!" target="_blank">
      <img src="https://img.shields.io/badge/Sign_Guestbook-6366F1?style=for-the-badge&logo=githubsponsors&logoColor=white" alt="Sign Guestbook"/>
    </a>
    <a href="https://github.com/krushannagori?tab=repositories" target="_blank">
      <img src="https://img.shields.io/badge/Explore_Repos-10B981?style=for-the-badge&logo=github&logoColor=white" alt="Explore Repos"/>
    </a>
  </p>

</div>

---

### 🖥️ Interactive Developer Console

> Click any drawer below to inspect my engineering profile, architecture focus, and categorized stack.

<details open>
<summary><b><code>$ cat whoami.yml</code> — Engineering Profile & Current Focus</b></summary>
<br/>

```yaml
name: Krishna Nagori
handle: "@krushannagori"
role: Software Engineer @ Infomerica
location: Hyderabad, India
portfolio: https://my-portfolio-plum-seven-36.vercel.app

focus_areas:
  - Distributed Microservices (Java 21, Spring Boot 3.5, Embedded Jetty)
  - Cloud & Serverless Infrastructure (AWS Lambda, SAM, DynamoDB, EC2, RDS, S3)
  - Real-Time Event Streaming (WebSocket, STOMP + SockJS)
  - Security Engineering (AES-256-GCM, PBKDF2, JWT, Secrets Manager)
  - Full-Stack Web & AI Backends (React 19, Node.js, OpenAI, PostgreSQL, MongoDB)

open_to:
  - High-impact backend & cloud architecture challenges
  - Open-source collaboration & technical discussions
```

</details>

<details>
<summary><b><code>$ ls stack/</code> — Full Tech Matrix & Tooling</b></summary>
<br/>

<div align="center">
  <img src="https://skillicons.dev/icons?i=java,spring,aws,docker,postgres,mysql,mongodb,dynamodb,python,js,ts,react,nodejs,express,git,github,postman,maven,linux,vscode" alt="Tech Stack" />
</div>

<br/>

| Domain | Technologies & Patterns |
| :--- | :--- |
| **Backend & Microservices** | `Java 21`, `Spring Boot 3.5`, `Spring Security (JWT)`, `Spring Data JPA`, `Hibernate`, `Embedded Jetty`, `Node.js`, `Express.js`, `OpenAPI 3 / Swagger` |
| **Cloud & Serverless** | `AWS Lambda`, `AWS SAM`, `API Gateway Authorizers`, `AWS Secrets Manager`, `EC2`, `S3`, `RDS`, `CloudWatch`, `Docker` |
| **Databases & Storage** | `PostgreSQL 16`, `MySQL`, `DynamoDB`, `MongoDB`, `H2` |
| **Frontend & Desktop** | `React 19`, `Vite`, `Tailwind CSS`, `Material 3`, `TypeScript`, `JavaScript (ES6+)`, `Python Tkinter` |
| **Security & Real-Time** | `AES-256-GCM`, `PBKDF2-HMAC-SHA256`, `HMAC-SHA256-CTR`, `WebSocket (STOMP + SockJS)`, `BCrypt` |

</details>

---

### 🏗️ Interactive Project & Architecture Explorer

> Expand any project card to inspect its live **system architecture diagram** (zoom & pan enabled by GitHub) and key engineering decisions.

<details>
<summary><b>🚚 Logistics & Delivery Tracking System</b> — <code>Java 21</code> · <code>Spring Boot 3.5</code> · <code>Jetty</code> · <code>WebSocket</code> · <code>React 19</code></summary>
<br/>

Enterprise cloud-native microservices platform managing freight & parcel lifecycles from order ingestion and warehouse sorting to carrier assignment and live GPS telemetry broadcasting.

```mermaid
flowchart LR
    Client["React 19 + Tailwind UI"] <-->|"REST & STOMP WebSocket"| Gateway["Spring Cloud / API Layer (Jetty)"]
    Gateway --> OrderSvc["Order & Manifest Service"]
    Gateway --> FleetSvc["Carrier & Dispatch Service"]
    Gateway --> TelemetrySvc["Live GPS Telemetry Broker"]
    OrderSvc --> DB[("PostgreSQL 16 (RDS)")]
    FleetSvc --> DB
    TelemetrySvc -->|"Real-Time Updates"| Client
    Gateway --> AWS["AWS (EC2 · S3 · CloudWatch)"]
```

- **Why Embedded Jetty**: Tuned servlet container footprint by excluding default Tomcat in favor of Jetty for high-throughput real-time connections.
- **Real-Time Telemetry**: Bi-directional `WebSocket + STOMP + SockJS` pipeline for instant shipment state transitions.
- 👉 [**Inspect Repository**](https://github.com/krushannagori/logistics-delivery-tracking-system)

</details>

<details>
<summary><b>🛡️ LinkVault</b> — <code>Python</code> · <code>AES-256-GCM</code> · <code>600k PBKDF2</code> · <code>Zero-Dependency Fallback</code></summary>
<br/>

Encrypted desktop bookmark and safe link manager engineered for local zero-trust storage and crash resilience.

```mermaid
flowchart LR
    Pass["Master Password"] -->|"600k PBKDF2-HMAC-SHA256"| Key["256-bit Derived Key"]
    Key --> Primary{"cryptography available?"}
    Primary -->|"Yes"| GCM["AES-256-GCM + AAD"]
    Primary -->|"No (Fallback)"| CTR["HMAC-SHA256-CTR Encrypt-then-MAC"]
    GCM --> Atomic["Atomic Save (.tmp -> flush -> fsync -> replace + .bak)"]
    CTR --> Atomic
```

- **Hardened Desktop UX**: 5-minute inactivity auto-lock, 30-second clipboard auto-clear, exponential unlock backoff, and strict `http://`/`https://` URL validation.
- 👉 [**Inspect Repository**](https://github.com/krushannagori/LinkVault)

</details>

<details>
<summary><b>🔐 User-Auth-App</b> — <code>Serverless AWS</code> · <code>Spring Boot on Lambda</code> · <code>SAM</code> · <code>DynamoDB</code></summary>
<br/>

Serverless authentication microservice built with AWS SAM, custom Lambda Token Authorizer, DynamoDB, and AWS Secrets Manager.

```mermaid
sequenceDiagram
    participant C as Client
    participant GW as API Gateway
    participant Auth as Lambda TOKEN Authorizer
    participant API as Spring Boot Lambda
    participant SM as AWS Secrets Manager
    participant DB as DynamoDB

    C->>GW: POST /login
    GW->>API: Invoke Auth Handler
    API->>DB: Verify BCrypt password
    API->>SM: Fetch JWT signing secret
    API-->>C: Signed JWT
    C->>GW: GET /profile (Bearer JWT)
    GW->>Auth: Validate JWT & check user in DynamoDB
    Auth-->>GW: Allow Policy
    GW->>API: Return Profile
```

- 👉 [**Inspect Repository**](https://github.com/krushannagori/-User-Auth-App)

</details>

<details>
<summary><b>📧 kgmail (Smart FIFO Gmail Clone)</b> — <code>Java 21</code> · <code>Spring Boot 3.4.5</code> · <code>JWT</code> · <code>Material 3</code></summary>
<br/>

Full-stack email client featuring a **Notification FIFO (First-In, First-Out) Priority Sorting Algorithm** so older unread messages never get buried beneath incoming newsletters, paired with JWT security, OpenAPI 3 / Swagger UI, and a Google Material 3 SPA.

- 👉 [**Inspect Repository**](https://github.com/krushannagori/kgmail)

</details>

<details>
<summary><b>🤖 AI & Full-Stack Showcase</b> — <code>chaos-harvester-backend</code> · <code>mern-mart</code> · <code>node-to-plate</code> · <code>My-Portfolio</code></summary>
<br/>

- [**chaos-harvester-backend**](https://github.com/krushannagori/chaos-harvester-backend) — Node.js + OpenAI scheduled pipeline transforming unstructured data into actionable insights.
- [**mern-mart**](https://github.com/krushannagori/mern-mart) — Full-stack MERN e-commerce platform with auth, cart, checkout, and admin management.
- [**node-to-plate**](https://github.com/krushannagori/node-to-plate) — Recipe management application with tagging, search, and full CRUD workflows.
- [**My-Portfolio**](https://github.com/krushannagori/My-Portfolio) — Personal MERN portfolio ([Live Demo](https://my-portfolio-plum-seven-36.vercel.app)).

</details>

---

### 🚀 Live Repository Spotlight

<!-- LIVE-REPOS:START -->
| Repository | Stack | Highlights | Stars | Updated |
| :--- | :---: | :--- | :---: | :---: |
| [**LinkVault**](https://github.com/krushannagori/LinkVault) | `Python` | Encrypted desktop bookmark and safe link manager built with Python & Tkinter (AES-256... | ⭐ 0 | `2026-11-10` |
| [**logistics-delivery-tracking-system**](https://github.com/krushannagori/logistics-delivery-tracking-system) | `JavaScript` | Enterprise Logistics & Delivery Tracking System - Microservices (Jetty, Spring Boot 3... | ⭐ 0 | `2026-08-17` |
| [**kgmail**](https://github.com/krushannagori/kgmail) | `Java` | Fullstack Gmail Clone with Smart FIFO Priority Queue (Spring Boot 3.4.5, Java 21, JWT) | ⭐ 0 | `2026-08-17` |
| [**claudelocal**](https://github.com/krushannagori/claudelocal) | `JavaScript` | Local React web client interface | ⭐ 0 | `2026-08-16` |
| [**-User-Auth-App**](https://github.com/krushannagori/-User-Auth-App) | `Java` | AWS Lambda Auth API with SAM | ⭐ 0 | `2026-07-02` |
| [**mern-mart**](https://github.com/krushannagori/mern-mart) | `JavaScript` | mern-mart is a full-stack e-commerce web app built using the MERN stack (MongoDB, Exp... | ⭐ 0 | `2025-05-20` |
<!-- LIVE-REPOS:END -->

---

### 📊 Self-Hosted Live Telemetry & Activity

<div align="center">
  <img src="./assets/github-stats.svg" alt="GitHub Telemetry" width="49%" />
  <img src="./assets/top-langs.svg" alt="Language DNA" width="49%" />
</div>

<br/>

<div align="center">
  <img src="./assets/activity-graph.svg" alt="30-Day Contribution Pulse" width="100%" />
</div>

<br/>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/github-contribution-grid-snake.svg" />
    <img alt="Contribution Snake Animation" src="./assets/github-contribution-grid-snake-dark.svg" width="100%" />
  </picture>
</div>

---

### 💬 Interactive Community Guestbook & AMA Wall

Want to say hello, ask a question about microservices/AWS, or endorse a skill? Click any action below — a GitHub Action automatically publishes your note right here!

<div align="center">
  <a href="https://github.com/krushannagori/krushannagori/issues/new?template=guestbook.yml&title=Guestbook%3A+Hello!">
    <img src="https://img.shields.io/badge/✍️_Sign_Guestbook-6366F1?style=for-the-badge" alt="Sign Guestbook"/>
  </a>
  <a href="https://github.com/krushannagori/krushannagori/issues/new?template=ama.yml&title=AMA%3A+">
    <img src="https://img.shields.io/badge/💬_Ask_Me_Anything-0EA5E9?style=for-the-badge" alt="Ask Me Anything"/>
  </a>
  <a href="https://github.com/krushannagori/krushannagori/issues/new?template=endorse.yml&title=Endorse%3A+Java+%26+Spring+Boot">
    <img src="https://img.shields.io/badge/⭐_Endorse_a_Skill-10B981?style=for-the-badge" alt="Endorse a Skill"/>
  </a>
</div>

<br/>

<!-- GUESTBOOK:START -->
| Visitor | Type | Note | Date |
| :--- | :---: | :--- | :---: |
| [@krushannagori](https://github.com/krushannagori) | `✍️ Guestbook` | Welcome to my interactive GitHub profile! Leave a note or AMA anytime. | `2026-12-06` |
<!-- GUESTBOOK:END -->

---

<div align="center">
  <img src="https://quotes-github-readme.vercel.app/api?type=horizontal&theme=tokyonight" alt="Daily Tech Quote" />
  <br/><br/>
  <!-- LAST-UPDATED:START -->
<sub>🔄 Live telemetry & repo spotlight auto-synced: `2026-12-06 16:51 UTC`</sub>
<!-- LAST-UPDATED:END -->
</div>
