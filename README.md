<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=13&duration=3000&pause=1000&color=3A6DF0&center=true&vCenter=true&width=700&lines=Dictionary+Attack+%E2%80%A2+Brute+Force+%E2%80%A2+Live+Log+%E2%80%A2+Multi-Hash" alt="Typing SVG" />

```
▓█████▄  ██▓  ██████  ▄████▄   ██▀███   ▄▄▄       ▄████▄   ██ ▄█▀
▒██▀ ██▌▓██▒▒██    ▒ ▒██▀ ▀█  ▓██ ▒ ██▒▒████▄    ▒██▀ ▀█   ██▄█▒ 
░██   █▌▒██▒░ ▓██▄   ▒▓█    ▄ ▓██ ░▄█ ▒▒██  ▀█▄  ▒▓█    ▄ ▓███▄░ 
░▓█▄   ▌░██░  ▒   ██▒▒▓▓▄ ▄██▒▒██▀▀█▄  ░██▄▄▄▄██ ▒▓▓▄ ▄██▒▓██ █▄ 
░▒████▓ ░██░▒██████▒▒▒ ▓███▀ ░░██▓ ▒██▒ ▓█   ▓██▒▒ ▓███▀ ░▒██▒ █▄
 ▒▒▓  ▒ ░▓  ▒ ▒▓▒ ▒ ░░ ░▒ ▒  ░░ ▒▓ ░▒▓░ ▒▒   ▓▒█░░ ░▒ ▒  ░▒ ▒▒ ▓▒
 ░ ▒  ▒  ▒ ░░ ░▒  ░ ░  ░  ▒     ░▒ ░ ▒░  ▒   ▒▒ ░  ░  ▒   ░ ░▒ ▒░
 ░ ░  ░  ▒ ░░  ░  ░  ░          ░░   ░   ░   ▒   ░        ░ ░░ ░ 
   ░     ░        ░  ░ ░         ░           ░  ░░ ░      ░  ░   
 ░                   ░                           ░               

███████╗████████╗ █████╗ ████████╗██╗ ██████╗ ███╗   ██╗
██╔════╝╚══██╔══╝██╔══██╗╚══██╔══╝██║██╔═══██╗████╗  ██║
███████╗   ██║   ███████║   ██║   ██║██║   ██║██╔██╗ ██║
╚════██║   ██║   ██╔══██║   ██║   ██║██║   ██║██║╚██╗██║
███████║   ██║   ██║  ██║   ██║   ██║╚██████╔╝██║ ╚████║
╚══════╝   ╚═╝   ╚═╝  ╚═╝   ╚═╝   ╚═╝ ╚═════╝ ╚═╝  ╚═══╝
```

<h3>

```diff
+ v2.0  ·  Dictionary · Brute Force · Live Log · Multi-Hash · STOP Control
```

</h3>

**© EXPLOITCARTEL**

<br>

[![Version](https://img.shields.io/badge/VERSION-2.0-ff4757?style=for-the-badge&logo=github&logoColor=white)]()
[![Platform](https://img.shields.io/badge/WINDOWS-x64-0078D6?style=for-the-badge&logo=windows&logoColor=white)]()
[![NoSetup](https://img.shields.io/badge/NO_SETUP-REQUIRED-2ed573?style=for-the-badge&logo=checkmarx&logoColor=white)]()
[![Python](https://img.shields.io/badge/PYTHON-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)]()
[![License](https://img.shields.io/badge/LICENSE-PRIVATE-eccc68?style=for-the-badge&logo=buymeacoffee&logoColor=black)]()

<br>

> ```
> ╔══════════════════════════════════════════╗
> ║   Download  →  Double-click  →  Crack    ║
> ║   No Python. No pip. No setup. Ever.     ║
> ╚══════════════════════════════════════════╝
> ```

</div>

---

## ⚡ Quick Start

```bash
1.  Download   →   cracking_station.exe
2.  Run        →   Double-click the .exe
3.  Input      →   Paste your hash(es), load a wordlist
4.  Crack      →   Hit [ RUN ] and watch the live log
```

---

## 🔥 What's New in v2.0

```diff
+ [NEW]  Brute Force engine  — itertools.product, a-z + 0-9, custom min/max length
+ [NEW]  STOP button         — kill any attack mid-run instantly
+ [NEW]  Live Try Log        — see every [TRY] and [BRUTE] attempt in real time
+ [NEW]  Multi-hash engine   — crack all hashes in one pass, removes found on match
+ [NEW]  Scrollbars          — log, treeview, and hash input all scrollable
+ [FIX]  Results table       — now shows attack type: dict / brute
```

---

## 🚀 Attack Flow

```
  You provide:   5f4dcc3b5aa765d61d8327deb882cf99
                 aaf4c61ddcc5e8a2dabede0f3b482cd9
                 │
                 ├── 🔍  Auto-detect hash type + confidence %
                 │
                 ├── 📖  PHASE 1 — Dictionary Attack
                 │         └── Every word in your .txt wordlist
                 │             [TRY] password → hash → compare
                 │
                 ├── 💥  PHASE 2 — Brute Force (if enabled)
                 │         └── All combos a-z + 0-9, length min→max
                 │             [BRUTE] aaa → hash → compare
                 │
                 └── 📊  Live results table → hash | password | algo | ms | type
```

---

## ✨ Features

### 🔐 Hash Engine
| Feature | Details |
|---------|---------|
| Auto-detection | Identifies MD5 / SHA-1 / SHA-224 / SHA-256 / SHA-384 / SHA-512 |
| Confidence score | Shows detection certainty (e.g. `MD5 • 90%`) |
| Multi-hash | Paste 10, 100, 1000 hashes — all cracked in one run |
| Algorithm selector | Force a specific algo or leave on **Auto** |

### ⚔️ Attack Modes
| Mode | How it works |
|------|-------------|
| **Dictionary** | Loads any `.txt` wordlist (rockyou, custom, etc.) |
| **Manual input** | Type candidate passwords directly in the GUI |
| **Brute Force** | Generates every combination — charset: `a-z` + `0-9` |

### ⚙️ Options
| Option | Description |
|--------|-------------|
| Case-sensitive | Toggle exact case matching |
| Trim whitespace | Auto-strip spaces from candidates |
| Min / Max length | Control brute force depth (e.g. 1–4 chars) |
| STOP button | Abort any running attack instantly |

### 📊 Live Results
- Real-time `[TRY]` / `[BRUTE]` log — every attempt visible
- Color-coded terminal log (`Consolas` font, green on dark)
- Results table: `#` · `Hash` · `Password` · `Algorithm` · `Time` · `Type`
- Final status: `Finished. Found X/Y`

---

## 🖼️ Interface

```
╔══════════════════════════════════════════════════════════════════════╗
║  🔐  CRACKING STATION  v2.0  ©exploitcartel                          ║
╠══════════════════════════════╦═══════════════════════════════════════╣
║  Hash input (one per line)   ║  #  │ Hash     │ Pass  │ Algo │ Type ║
║  ┌──────────────────────┐▲   ║  1  │ 5f4dcc.. │ pass  │ MD5  │ dict ║
║  │ 5f4dcc3b5aa765d6...  ││   ║  2  │ aaf4c6.. │ hello │ SHA1 │brute ║
║  │ aaf4c61ddcc5e8a2...  ││   ║                                       ║
║  └──────────────────────┘▼   ║                                       ║
║                              ║                                       ║
║  Detected: MD5 (90%)         ║                                       ║
║  [Identify]      [Auto  ▼]   ║                                       ║
║                              ║                                       ║
║  Manual Wordlist             ║                                       ║
║  ┌──────────────────────┐    ║                                       ║
║  │ admin                │    ║                                       ║
║  │ password123          │    ║                                       ║
║  └──────────────────────┘    ║                                       ║
║  [Load .txt]  rockyou.txt    ║                                       ║
║                              ║                                       ║
║  ☑ Trim  ☐ Case-sensitive    ║                                       ║
║                              ║                                       ║
║  ┌ Brute Force Settings ──┐  ║                                       ║
║  │ ☑ Enable Brute Force   │  ║                                       ║
║  │ Min: [1]   Max: [4]    │  ║                                       ║
║  └────────────────────────┘  ║                                       ║
║                              ║                                       ║
║  [ RUN ]  [ STOP ]  [Clear]  ║                                       ║
║  ● Mode: Dictionary...       ║                                       ║
║  ┌──────────────────────┐▲   ║                                       ║
║  │[*] SHA-256 Wordlist  ││   ║                                       ║
║  │[TRY] password        ││   ║                                       ║
║  │[TRY] admin           ││   ║                                       ║
║  │[+++] MATCH: password ││   ║                                       ║
║  └──────────────────────┘▼   ║                                       ║
╚══════════════════════════════╩═══════════════════════════════════════╝
```

---

## 🔐 Supported Algorithms

| Algorithm | Length | Example Hash |
|-----------|--------|-------------|
| **MD5** | 32 | `5f4dcc3b5aa765d61d8327deb882cf99` |
| **SHA-1** | 40 | `5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8` |
| **SHA-224** | 56 | `d9014c4624844aa5bac314773d6b689ad467fa4e1d1a50a1b8a99d5a` |
| **SHA-256** | 64 | `5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef7...` |
| **SHA-384** | 96 | `a8b64babd0aca91a59bdbb7761b421d4f2bb38280d3a75ba0f21f9...` |
| **SHA-512** | 128 | `b109f3bbbc244eb82441917ed06d618b9008dd09b3befd1b5e07394...` |

---

## 📦 Download

| File | Platform | Notes |
|------|----------|-------|
| `cracking_station.exe` | Windows 10/11 x64 | Standalone — no Python needed |
| `salt_hash_update_brute.py` | Any OS + Python 3 | Source code |

> ⬇️ **[Download Latest Release](../../releases/latest)**

> ⚠️ Windows SmartScreen may flag unsigned executables — click **More info → Run anyway**. Verify on [VirusTotal](https://www.virustotal.com) if needed.

---

## 🖥️ Run from Source

```bash
git clone https://github.com/exploitcartel/simple_hash_cracker_windows.git
cd simple_hash_cracker_windows
python salt_hash_update_brute.py
```

> **Zero dependencies.** Pure Python 3 standard library only — `tkinter`, `hashlib`, `itertools`, `threading`.

---

## ⚠️ Legal Disclaimer

```
╔══════════════════════════════════════════════════╗
║            E D U C A T I O N A L                ║
║               U S E   O N L Y                   ╠══╗
╠══════════════════════════════════════════════════╣  ║
║  ✓  Only test hashes YOU OWN                    ║  ║
║  ✓  Only use with EXPLICIT written permission   ║  ║
║  ✗  Unauthorized cracking is ILLEGAL            ║  ║
║  ✗  Author holds ZERO liability for misuse      ║  ║
╚══════════════════════════════════════════════════╝  ║
   ╚═════════════════════════════════════════════════╝
```

---

<div align="center">

```
█▀▀ ▀▄▀ █▀█ █░░ █▀█ █ ▀█▀ █▀▀ ▄▀█ █▀█ ▀█▀ █▀▀ █░░
██▄ █░█ █▀▀ █▄▄ █▄█ █ ░█░ █▄▄ █▀█ █▀▄ ░█░ ██▄ █▄▄
```

**© exploitcartel 2026 — EXPLOITCARTEL**

*Security Research & Education*

[![GitHub](https://img.shields.io/badge/GitHub-exploitcartel-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/exploitcartel)

*Cracking Station v2.0 — Educational Use Only*

</div>
