<!-- ╔══════════════════════════════════════════════════════════════════╗ -->
<!--                        Developed by Syed Muhammad Tayyab            -->
<!-- ╚══════════════════════════════════════════════════════════════════╝ -->

<a name="top"></a>

<!-- ============================ HEADER WAVE ============================ -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0a0d12,50:4dd9c7,100:6dffb0&height=210&section=header&text=SIGNAL%20%2F%2F%20AUTH%20PROBE&fontSize=46&fontColor=ffffff&fontAlignY=38&desc=Developed%20by%20Syed%20Muhammad%20Tayyab&descSize=18&descAlignY=60" alt="Signal // Auth Probe" />
</p>

<!-- ============================ TYPING SVG ============================ -->
<p align="center">
  <a href="https://github.com/Syed-Muhammad-Tayyab">
    <img src="https://readme-typing-svg.demolab.com?font=IBM+Plex+Mono&weight=600&size=20&pause=1000&color=4DD9C7&center=true&vCenter=true&width=700&lines=Local+brute-force+testing+console+for+OWASP+Juice+Shop;Flask+backend+%2B+live+Server-Sent+Events+stream;Wordlist+%26+charset+modes+%E2%80%94+oscilloscope+HUD;For+authorized%2C+educational%2C+lab-only+use" alt="Typing SVG" />
  </a>
</p>

<!-- ============================ BADGES ============================ -->
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-ffb84d?style=for-the-badge&logo=python&logoColor=0a0d12" alt="Python" />
  <img src="https://img.shields.io/badge/Flask-backend-4dd9c7?style=for-the-badge&logo=flask&logoColor=0a0d12" alt="Flask" />
  <img src="https://img.shields.io/badge/SSE-live_stream-6dffb0?style=for-the-badge&logo=serverfault&logoColor=0a0d12" alt="SSE" />
  <img src="https://img.shields.io/badge/OWASP-Juice_Shop-ff5c5c?style=for-the-badge&logo=owasp&logoColor=white" alt="OWASP Juice Shop" />
  <img src="https://img.shields.io/badge/License-MIT-dfe8ec?style=for-the-badge" alt="MIT" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Use-Authorized_%2F_Lab_Only-ff5c5c?style=flat-square" alt="Authorized use only" />
  <img src="https://img.shields.io/badge/Status-Active-6dffb0?style=flat-square" alt="Status" />
  <img src="https://img.shields.io/badge/Platform-Cross--platform-4dd9c7?style=flat-square" alt="Platform" />
</p>

<!-- ============================ NAV ============================ -->
<p align="center">
  <a href="#-about">About</a> &nbsp;•&nbsp;
  <a href="#-screenshots">Screenshots</a> &nbsp;•&nbsp;
  <a href="#-features">Features</a> &nbsp;•&nbsp;
  <a href="#-tech-stack">Tech Stack</a> &nbsp;•&nbsp;
  <a href="#-how-it-works">How It Works</a> &nbsp;•&nbsp;
  <a href="#-getting-started">Getting Started</a> &nbsp;•&nbsp;
  <a href="#-usage">Usage</a> &nbsp;•&nbsp;
  <a href="#-disclaimer">Disclaimer</a>
</p>

<br/>

> [!WARNING]
> **This is an offensive-security training tool.** It is built to run against your **own local [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/)** instance for learning how credential brute-forcing, rate-limiting, and account lockout behave. Running it against any system you do not own or have **explicit written permission** to test is illegal. See the [Disclaimer](#-disclaimer).

<br/>

<!-- ============================ TOC ============================ -->
<details>
  <summary><b>📑 Table of Contents</b></summary>

- [🧭 About](#-about)
- [🖼️ Screenshots](#-screenshots)
- [✨ Features](#-features)
- [🧰 Tech Stack](#-tech-stack)
- [⚙️ How It Works](#-how-it-works)
- [🗂️ Project Structure](#-project-structure)
- [🚀 Getting Started](#-getting-started)
- [🎮 Usage](#-usage)
- [🔌 Plugging In Your Own Algorithm](#-plugging-in-your-own-algorithm)
- [🎨 Interface Palette](#-interface-palette)
- [🗺️ Roadmap](#-roadmap)
- [❓ FAQ](#-faq)
- [⚖️ Disclaimer](#-disclaimer)
- [📜 License](#-license)
- [👤 Author](#-author)

</details>

<br/>

<!-- ============================ ABOUT ============================ -->
## 🧭 About

**Signal // Auth Probe** (a.k.a. *Show Brute*) is a self-contained **local web console** for practising authentication brute-force testing against an **OWASP Juice Shop** instance running on your own machine.

Instead of a raw terminal loop, it gives you a mission-control style HUD: a live **oscilloscope** that pulses on every attempt, real-time **attempts / rate / elapsed** stats, and a streaming **console** — all driven by a Flask backend over **Server-Sent Events**. Every HTTP request to the target is made **server-side**, so there are no browser CORS issues and the UI stays responsive.

It was built as a cybersecurity learning project to study how login endpoints respond under pressure: success detection, `429` rate-limiting back-off, and wordlist vs. charset strategies — and it's designed so you can drop in your own **BFS / DFS / CSP** password-generation algorithms with a single edit.

<div align="center">

| 🎯 Purpose | 🧪 Target | 🔒 Scope |
|:---:|:---:|:---:|
| Learn auth brute-force mechanics | Local OWASP Juice Shop | Authorized / lab only |

</div>

<br/>

<!-- ============================ SCREENSHOTS ============================ -->
## 🖼️ Screenshots

<div align="center">

### Live run — password recovered
<img src="docs/screenshots/console-cracked.png" alt="Signal Auth Probe — cracked state" width="90%" />

<br/><br/>

### Idle — configured and ready to arm
<img src="docs/screenshots/console-idle.png" alt="Signal Auth Probe — idle state" width="90%" />

</div>

<br/>

<!-- ============================ FEATURES ============================ -->
## ✨ Features

| | Feature | Description |
|:---:|:---|:---|
| 🎛️ | **Mission-control HUD** | Oscilloscope signal, live stats grid, and a colour-coded streaming console. |
| 📡 | **Server-Sent Events** | Results stream live from backend to browser — no polling, no page reloads. |
| 🧾 | **Wordlist mode** | Load any `.txt` wordlist from the browser and test entries one per line. |
| 🔡 | **Brute-force mode** | Generate candidates from a charset with configurable min/max length. |
| ⏱️ | **Rate / timing stats** | Attempts, requests-per-second, and elapsed time, updated per attempt. |
| 🚦 | **`429` back-off** | Detects rate-limit responses and automatically backs off before retrying. |
| 🛑 | **Arm / Stop control** | A physical-switch style control starts and cleanly halts the run. |
| 🧷 | **localhost guardrail** | Warns and asks for confirmation if the target isn't `localhost` / `127.0.0.1`. |
| 🧩 | **Pluggable engine** | Swap in your own BFS / DFS / CSP generators by editing one file. |
| 🖥️ | **Server-side requests** | All traffic to the target is made by Flask — zero CORS friction. |

<br/>

<!-- ============================ TECH STACK ============================ -->
## 🧰 Tech Stack

<div align="center">

| Layer | Technology |
|:---|:---|
| **Backend** | Python 3 · Flask · `requests` |
| **Streaming** | Server-Sent Events (`text/event-stream`) |
| **Concurrency** | `threading` + `queue` (attack worker ↔ event stream) |
| **Frontend** | Vanilla HTML / CSS / JavaScript |
| **Visuals** | Canvas oscilloscope · IBM Plex Mono · custom dark HUD theme |
| **Target** | OWASP Juice Shop (local Docker) |

</div>

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,flask,html,css,js,docker" alt="Tech stack icons" />
</p>

<br/>

<!-- ============================ HOW IT WORKS ============================ -->
## ⚙️ How It Works

```mermaid
flowchart LR
    A[Browser UI<br/>index.html] -- POST /api/start --> B[Flask app.py]
    B -- spawn worker thread --> C[run_attack]
    C -- mode + params --> D[engine.py<br/>password_stream]
    D -- yields guesses --> C
    C -- POST login --> E[(OWASP Juice Shop<br/>localhost:3000)]
    E -- 200 / 401 / 429 --> C
    C -- push events --> F[[event queue]]
    F -- GET /api/stream SSE --> A
    A -- STOP --> G[/api/stop sets flag/] --> C
```

**Request lifecycle**

1. You configure the target endpoint, email, and mode, then **arm** the switch.
2. The UI `POST`s your config to `/api/start`; Flask launches a **daemon worker thread**.
3. The worker pulls candidate passwords from `engine.password_stream()` and `POST`s each to the login endpoint **server-side**.
4. Each outcome (`attempt`, `ratelimit`, `success`, `exhausted`, `stopped`, `error`) is pushed onto a thread-safe **queue**.
5. The browser's `EventSource` consumes `/api/stream` and renders stats, the oscilloscope, and the console in real time.
6. Hitting **STOP** sets a stop flag the worker checks between attempts for a clean halt.

<br/>

<!-- ============================ STRUCTURE ============================ -->
## 🗂️ Project Structure

```text
ShowBrute/
├── app.py                 # Flask backend — routes, worker thread, SSE stream
├── engine.py              # Password generation core (wordlist / brute force / pluggable)
├── requirements.txt       # Python dependencies (flask, requests)
├── templates/
│   └── index.html         # Single-page HUD (served by Flask)
├── docs/
│   └── screenshots/       # README imagery
├── .gitattributes         # Enforces LF line endings across the repo
├── .gitignore
├── .editorconfig
├── LICENSE                # MIT
└── README.md
```

<br/>

<!-- ============================ GETTING STARTED ============================ -->
## 🚀 Getting Started

### 1 — Prerequisites

- **Python 3.10+**
- **Docker** (to run Juice Shop locally)

### 2 — Start your local Juice Shop

```bash
docker run --rm -d -p 3000:3000 bkimminich/juice-shop
```

Confirm it's up at **http://localhost:3000**.

### 3 — Install & run the console

```bash
# clone
git clone https://github.com/Syed-Muhammad-Tayyab/Signal-Auth-Probe.git
cd Signal-Auth-Probe/ShowBrute

# (optional) virtual environment
python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate

# dependencies
pip install -r requirements.txt

# launch
python app.py
```

### 4 — Open the console

Navigate to **http://localhost:5000** 🎉

<br/>

<!-- ============================ USAGE ============================ -->
## 🎮 Usage

1. **Target** — paste your Juice Shop login endpoint, e.g. `http://localhost:3000/rest/user/login`, and the email to test (e.g. `admin@juice-sh.op`).
2. **Attack mode:**
   - **Wordlist** — click the drop zone and load a `.txt` file (one password per line).
   - **Brute force** — enter a **charset** and **min/max length**; the engine generates every combination.
3. **Delay** — set a per-attempt delay (seconds) to pace requests and stay realistic.
4. **Arm** — click **START**. Watch the oscilloscope, stats, and console update live.
5. **Stop** — click **STOP** at any time for a clean halt.

> [!TIP]
> Keep a small **delay** and a modest charset/length while learning — brute-force space grows exponentially, and Juice Shop's rate-limiting (`429`) will kick in, which is exactly the behaviour this tool is built to let you observe.

<br/>

<!-- ============================ PLUGGABLE ============================ -->
## 🔌 Plugging In Your Own Algorithm

`engine.py` is the **only** file you need to touch to add your own generators. `password_stream()` just has to `yield` one guess (a `str`) at a time — everything else (HTTP, stats, streaming, stop handling) is already wired up.

```python
# engine.py
from my_cracker import bfs_generate, dfs_generate, csp_generate

def password_stream(mode, wordlist_lines=None, charset=None, min_len=1, max_len=4):
    if mode == "bfs":
        yield from bfs_generate(charset, min_len, max_len)
    elif mode == "dfs":
        yield from dfs_generate(charset, min_len, max_len)
    elif mode == "csp":
        yield from csp_generate(charset, min_len, max_len)
    ...
```

Add a matching mode button in `templates/index.html` and you're done — no changes to `app.py` required.

<br/>

<!-- ============================ PALETTE ============================ -->
## 🎨 Interface Palette

| Swatch | Token | Hex |
|:---:|:---|:---|
| 🟩 | `--glow` | `#6dffb0` |
| 🟦 | `--cyan` | `#4dd9c7` |
| 🟧 | `--amber` | `#ffb84d` |
| 🟥 | `--red` | `#ff5c5c` |
| ⬛ | `--bg` | `#0a0d12` |
| ⬜ | `--text` | `#dfe8ec` |

<br/>

<!-- ============================ ROADMAP ============================ -->
## 🗺️ Roadmap

- [x] Wordlist mode
- [x] Charset brute-force mode
- [x] Live SSE console + oscilloscope
- [x] `429` rate-limit back-off
- [x] localhost guardrail
- [ ] Pause / resume a run
- [ ] Session export (CSV / JSON of attempts)
- [ ] Pluggable BFS / DFS / CSP presets shipped in-repo
- [ ] Multiple target profiles

<br/>

<!-- ============================ FAQ ============================ -->
## ❓ FAQ

<details>
  <summary><b>Does this work against any website?</b></summary>
  <br/>
  It is built and intended for a <b>local OWASP Juice Shop</b> instance you control. The UI warns you when the target isn't localhost. Using it against systems you don't own or have written permission to test is illegal — don't.
</details>

<details>
  <summary><b>Why Server-Sent Events instead of WebSockets?</b></summary>
  <br/>
  The data flow is one-way (backend → browser) and SSE is simpler, auto-reconnects, and needs no extra dependencies.
</details>

<details>
  <summary><b>The oscilloscope is flat / nothing streams.</b></summary>
  <br/>
  Make sure <code>python app.py</code> is running and you opened <code>http://localhost:5000</code> (not the HTML file directly). The live stream needs the Flask backend.
</details>

<details>
  <summary><b>I'm on Windows and Git keeps warning about LF/CRLF.</b></summary>
  <br/>
  The repo ships a <code>.gitattributes</code> with <code>* text=auto eol=lf</code>, so checkouts stay consistent and the warning won't appear for these files.
</details>

<br/>

<!-- ============================ DISCLAIMER ============================ -->
## ⚖️ Disclaimer

This project is provided **strictly for educational purposes and authorized security testing** against systems you **own** or have **explicit written permission** to assess — specifically a **local OWASP Juice Shop** instance.

Unauthorized access to computer systems is a crime under laws such as the **Computer Fraud and Abuse Act (CFAA)**, the **UK Computer Misuse Act**, Pakistan's **PECA 2016**, and equivalent legislation worldwide. The author accepts **no liability** for any misuse or damage caused by this software. **You are solely responsible for your actions.**

<br/>

<!-- ============================ LICENSE ============================ -->
## 📜 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for details.

<br/>

<!-- ============================ AUTHOR ============================ -->
## 👤 Author

<div align="center">

### Developed by **Syed Muhammad Tayyab**
*BSCS — Information Security · Cybersecurity enthusiast · Red Team intern*

<a href="https://github.com/Syed-Muhammad-Tayyab">
  <img src="https://img.shields.io/badge/GitHub-Syed--Muhammad--Tayyab-0a0d12?style=for-the-badge&logo=github&logoColor=4dd9c7" alt="GitHub" />
</a>

<br/><br/>

⭐ **If this helped you learn, consider starring the repo!** ⭐

</div>

<br/>

<p align="center">
  <a href="#top">⬆ Back to top</a>
</p>

<!-- ============================ FOOTER WAVE ============================ -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:6dffb0,50:4dd9c7,100:0a0d12&height=120&section=footer&text=Developed%20by%20Syed%20Muhammad%20Tayyab&fontSize=16&fontColor=ffffff&fontAlignY=75" alt="footer — Developed by Syed Muhammad Tayyab" />
</p>
