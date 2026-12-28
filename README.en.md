# Vercel CLI One-Click Kit (macOS)

[한국어](README.md) · English

A practice kit for Mac that lets you try the Vercel command-line tool by **clicking buttons** and **typing a confirmation word in Terminal**.

> **This is an unofficial kit.** It is not made, approved or sponsored by Vercel Inc. Copyright © 2026 SoDam AI Studio, Apache License 2.0.

## Contents

1. [About](#1-about)
2. [Key features](#2-key-features)
3. [Screen preview](#3-screen-preview)
4. [Words to know first](#4-words-to-know-first)
5. [Supported environment and cost](#5-supported-environment-and-cost)
6. [Before you start](#6-before-you-start)
7. [Required software](#7-required-software)
8. [Getting the kit](#8-getting-the-kit)
9. [Installation](#9-installation)
10. [Quick start](#10-quick-start)
11. [Running the kit](#11-running-the-kit)
12. [Settings](#12-settings)
13. [Usage](#13-usage)
14. [Menu and commands](#14-menu-and-commands)
15. [How it works](#15-how-it-works)
16. [Workflow](#16-workflow)
17. [Architecture](#17-architecture)
18. [Security and data flow](#18-security-and-data-flow)
19. [Files and locations](#19-files-and-locations)
20. [Test, build, distribute (developers and admins)](#20-test-build-distribute-developers-and-admins)
21. [Troubleshooting](#21-troubleshooting)
22. [FAQ](#22-faq)
23. [Changes](#23-changes)
24. [Legal, copyright, license and commercial use](#24-legal-copyright-license-and-commercial-use)

---

## 1. About

**Vercel** is a service that puts your website online so that it can be opened at a web address. Vercel can also be operated with typed commands (a CLI). This kit turns those commands into buttons for practice.

- **Who it is for:** first-time computer users, non-developers, students and instructors
- **What you do:** install → log in → choose a folder → link a project → deploy, in order
- **How it behaves:** you click a button in the browser, Terminal asks you to confirm, and nothing runs until you type the requested word (checking the installation, choosing a folder and showing error help run at once)
- **What it does not do:** it never goes ahead without confirmation. Windows and Linux are not supported.

## 2. Key features

- 40 buttons on a browser screen. If the browser cannot be used, a numbered menu does the same things.
- Before anything is run, you type a confirmation word in Terminal. Publishing and most delete actions ask for a different word, such as `확인`.
- The folder is checked before deployment. It stops if it finds a file name that looks secret, or a symbolic link.
- The Vercel CLI is installed in a folder reserved for this kit. No administrator install (`sudo`) is needed and your existing installation is left alone.
- When cleaning up settings, items are moved to the **Trash** instead of being deleted.
- Light and dark screen, the 10 most recent actions, and help for common errors.

## 3. Screen preview

![The kit's first screen: installation status and working folder at the top, then button groups for Start, Install and account, Project, Deployment management, Environment and domain, Publish, Delete, Settings cleanup and Help](docs/images/dashboard.png)

This is the first screen before anything has been installed. The image was rendered from the kit's screen code with the Edge browser on Windows, so fonts may look slightly different on a Mac. **The screen text is in Korean only.** This document gives each Korean button name with its meaning.

## 4. Words to know first

| Word | Meaning |
|---|---|
| Terminal | The Mac app for typing commands. Press `Command + Space` and search for `Terminal`. |
| CLI | A program you use by typing commands |
| Deploy | Uploading the website files on your computer so they can be opened at a web address |
| Preview / production deployment | An address for trying things out / the address of the real service |
| Practice folder | The folder that holds the website files you upload |
| Linking a project | Recording that "this folder is that Vercel project" |
| Environment variable | A setting that a program reads. It may hold passwords or keys. |
| Homebrew | A software installer for Mac |
| Node.js · npm | The program that runs the Vercel CLI · its installer tool |
| Python | The programming language this kit is written in |

## 5. Supported environment and cost

| Item | Details |
|---|---|
| Operating system | macOS. The kit does not check the version. Homebrew, which it works with, officially supports [macOS Sequoia 15 or later](https://docs.brew.sh/Installation). |
| Computer | Apple Silicon (M series) recommended. Intel Macs have a [lower Homebrew support tier](https://docs.brew.sh/Support-Tiers). |
| Not supported | Windows, Linux |
| Internet | Needed for installation, login and deployment |

| Cost | Details |
|---|---|
| This kit | Free (Apache-2.0) |
| Python · Homebrew · Node.js · Vercel CLI | Free open-source software |
| Vercel service | Hobby plan $0 per month, **personal and non-commercial use only**. Pro plan from $20 per month. ([Pricing](https://vercel.com/pricing), checked 2026-12-28, may change) |
| Your own domain name | Bought separately if you want one |

> **Verification status (2026-12-28):** The contents of this document were checked by analysing the kit's code and by simulated runs on Windows with stand-in tools. **Installation, login and deployment have not yet been tried on a real Mac.** Before a class, follow [10. Quick start](#10-quick-start) on one Mac first.

## 6. Before you start

**Required**

- A Mac and the password of its administrator account (needed to install programs)
- An internet connection
- A [Vercel account](https://vercel.com/signup)
- The kit ZIP file
- A website folder to upload (if you have none, you make one in [10. Quick start](#10-quick-start))

**Optional**

- A domain you own (only for the domain buttons)

## 7. Required software

| Program | Type | Version | Official source | Installed at |
|---|---|---|---|---|
| Python 3 | **Required** | 3.9 or later | [python.org](https://www.python.org/downloads/macos/) | `/usr/local/bin/python3`, etc. |
| Node.js | **Required** | 22 or later (the kit button installs 24) | [nodejs.org](https://nodejs.org/en/download) or Homebrew | Depends on the method |
| Homebrew | Optional (required only for the kit's `Node.js 설치` button) | Latest | [brew.sh](https://brew.sh/) | Apple Silicon `/opt/homebrew`, Intel `/usr/local` |
| Vercel CLI | **Required** (installed by a kit button) | Latest at install time (version 69.10.0 was analysed for this document) | [Vercel CLI documentation](https://vercel.com/docs/cli) | `~/.local/share/sodam-vercel` |
| Web browser | Optional (numbered menu without it) | Latest | The Mac's Safari works | — |

`~` means your home folder.

## 8. Getting the kit

1. On the [latest release](https://github.com/sodam-ai/Vercel-CLI_One-Click_Kit_MacOS/releases/latest) page, download `Vercel-CLI_One-Click_Kit_MacOS.zip` under **Assets**. You can download it without a GitHub account. If the page does not open, get the ZIP file from your instructor or distributor.
2. Double-click the ZIP file in Finder. A `vercel-kit` folder appears.
3. We recommend putting the `vercel-kit` folder in your **Documents** folder. The instructions below assume this location.
4. Keep the files in the folder **together**. Moving only one of them stops the kit from working.

You can also use the green **Code** button → **Download ZIP** on the [repository](https://github.com/sodam-ai/Vercel-CLI_One-Click_Kit_MacOS). The folder is then named `…-main`, so rename it to `vercel-kit`. That download also includes changes made after the release.

Only run a ZIP from the address above or from someone you trust.

## 9. Installation

You only need to do this once.

### 9-1. Give permission to run

Depending on how the ZIP was made, the "may be run" mark can be lost. Open [Terminal](#4-words-to-know-first), paste the two lines below and press `Return`.

```bash
cd ~/Documents/vercel-kit
chmod 755 *.command
```

- **Normal:** nothing is printed and the next input line appears.
- **`No such file or directory`:** the folder is somewhere else. Type `cd ` (with a space after it), drag the kit folder into the Terminal window and press `Return`.

See: [Apple — Make a file executable](https://support.apple.com/guide/terminal/make-a-file-executable-apdd100908f-06b3-4e63-8a87-32e71241bab4/mac)

### 9-2. If a security warning appears on first run

macOS may block files downloaded from the internet. Continue only if you trust the distributor.

1. Double-click `시작.command`. If a warning appears, close it.
2. Open **Apple menu → System Settings → Privacy & Security** and scroll down.
3. Click **Open Anyway**, then click **Open** in the window that appears.

See: [Apple — Open an app from an unknown developer](https://support.apple.com/en-us/102445). Do not turn off the Mac's security features altogether.

### 9-3. Check Python

```bash
python3 --version
```

- **Normal:** a number of `Python 3.9` or higher appears.
- **Missing or older:** download and install the macOS installer from [python.org](https://www.python.org/downloads/macos/).
- **If a window asks to install developer tools:** you can cancel it and use the python.org installer instead.

### 9-4. Prepare Node.js (one of two ways)

**Way A — Homebrew + kit button** (recommended for Apple Silicon)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

- It is normal that nothing shows while you type your password.
- When it finishes, follow the **Next steps** shown on screen.
- If the kit was already running, quit it with `Control + C` and start it again, then click the `Node.js 설치` (Install Node.js) button. (The kit looks for Homebrew when it starts.)

**Way B — the official Node.js installer** (recommended for Intel Macs)

Download and install the macOS installer (`.pkg`) from [nodejs.org](https://nodejs.org/en/download). You then do not need Homebrew, and you skip the kit's `Node.js 설치` button.

> Intel Macs have [no ready-made file](https://formulae.brew.sh/formula/node@24) for Homebrew's `node@24`, so it is built on your Mac, which can take a very long time.

The kit cannot find a Node.js installed with `nvm`. Use way A or B.

### 9-5. Install the Vercel CLI

Start the kit, click `CLI 설치·업데이트` (Install or update CLI), and type `진행` in Terminal. It is done when Terminal shows `전용 경로 작업 완료`.

## 10. Quick start

The order to follow after installation. **Type in Terminal** means the Terminal window that the kit opened. The confirmation words are Korean; copy and paste them: `진행`, `조회`, `확인`.

| Step | What to do | Type in Terminal | Normal result |
|---|---|---|---|
| 1 | Double-click `시작.command` | — | The button screen opens in the browser |
| 2 | `설치 경로 점검` (Check installation) | — | Shows `node 있음`, `npm 있음`, `vercel 있음` and so on (`있음` = found) |
| 3 | `로그인` (Log in) | `진행` | After you approve in the browser: `완료 · 로그인` |
| 4 | `계정 확인` (Check account) | `진행` | Terminal shows your account name |
| 5 | Make a practice folder (commands below) | — | Finishes without errors |
| 6 | `실습 폴더 선택` (Choose practice folder) | — | `폴더 선택 완료 · vercel-practice` |
| 7 | `프로젝트 연결` (Link project) | `조회` → `진행`, then answer the CLI's questions | `완료 · 프로젝트 연결` |
| 8 | `미리보기 배포` (Preview deployment) | `조회` → `확인` | Terminal shows the preview address |

Run the commands for step 5 in a **new Terminal window** (`Command + N`). They overwrite a file of the same name, so use them only for a new folder.

```bash
mkdir -p ~/Documents/vercel-practice
echo '<h1>Hello</h1>' > ~/Documents/vercel-practice/index.html
```

During `프로젝트 연결` the CLI asks, **in English**, for things such as the team, whether to use an existing project, the project name and where the code is. Choose with the arrow keys and press `Return`. A value already filled in can be accepted with `Return` alone.

## 11. Running the kit

| Way | How | When |
|---|---|---|
| Button screen | Double-click `시작.command` | Normally |
| Numbered menu | Double-click `터미널.command` | When the browser does not open |
| From Terminal | `cd ~/Documents/vercel-kit`, then `./시작.command` or `./시작.command --terminal` | When double-clicking does not work |

- **To quit:** press `Control + C` in the Terminal window. While an action is running or a confirmation is being asked, this only cancels that action, so press it once more. In the numbered menu, type `0`.
- The kit keeps running if you close the browser tab. Open the `http://127.0.0.1:number` address shown in Terminal again. The number changes every time you start.
- Closing the Terminal window ends the kit.

## 12. Settings

There is no settings file or environment variable to create.

| Setting | How | How long it is remembered |
|---|---|---|
| Practice folder | `실습 폴더 선택` button | While the kit is running. Choose again after restarting. |
| Screen brightness | `☀` `☾` at the top right | After a restart the address changes, so the screen may follow the Mac setting again. |
| Vercel team | `팀 목록` (List teams) → `팀 바꾸기` (Switch team) | The Vercel CLI remembers it. |

### Turning off usage statistics (optional)

The Vercel CLI and Homebrew [send usage statistics](https://vercel.com/docs/cli/about-telemetry) by default. To stop this, run the following in a new Terminal window.

```bash
# Vercel CLI: Apple Silicon Mac with Node.js installed by Homebrew
PATH="/opt/homebrew/opt/node@24/bin:$PATH" ~/.local/share/sodam-vercel/bin/vercel telemetry disable

# Vercel CLI: with the nodejs.org installer
~/.local/share/sodam-vercel/bin/vercel telemetry disable

# Homebrew (https://docs.brew.sh/Analytics)
brew analytics off
```

With Homebrew on an Intel Mac, replace `/opt/homebrew` in the first command with `/usr/local`.

## 13. Usage

### Screen layout

From top to bottom: the **status box** (installation, working folder, last result), the **button groups**, **recent actions in this window**, **follow along with pictures**, and **causes and fixes by error**. The status box refreshes about every 2 seconds.

### One action from start to finish

1. Click a button. Other buttons cannot be clicked until the action ends.
2. Go to the Terminal window and read the target and the notice. (For install and remove actions the actual command appears after you type the word.)
3. Type the requested confirmation word.
4. Check the result in Terminal. The status box shows only a short summary, such as `완료 · 로그인` (done) or `중단 · …` (stopped).

### Confirmation words

| Type this | When |
|---|---|
| `진행` (proceed) | Most actions |
| `조회` (look up) | Actions that first check the current account |
| `확인` (confirm) | Publishing (deployment, domain) and deleting |
| `제거` (remove) | Removing the kit's CLI |
| `휴지통 이동` (move to Trash) | Settings cleanup |
| `재시도` (retry) | Trying once more after `Node.js 설치` fails |

Typing anything else **cancels** the action and changes nothing. (In settings cleanup, typing a different folder name skips only that item.) Leaving an address or name empty also cancels. Values starting with `-` are not accepted.

### Behaviour that often confuses

- **`새 프로젝트 시작` (New project):** choosing an example from the list creates a **new folder inside** the practice folder. Before deploying, use `실습 폴더 선택` to choose that new folder, then run `프로젝트 연결`.
- **`내 Mac에서 실행` (Run on my Mac):** the site is usually at `http://localhost:3000`. Open the address shown in Terminal. To stop it, press `Control + C` **once**. It is normal if the status box then says `중단 · 경로와 권한을 확인하세요.` Pressing it again quits the kit.
- **`.env.local` appearing after `프로젝트 연결`:** the Vercel CLI writes a short-lived token into this file. You can leave it there.
- **After `변수 받기` (Pull variables):** if `.env.local` has any line other than the token and the notes (values you saved on Vercel, or ones Vercel adds by itself), preview and production deployment, `프로젝트 연결`, `설정 받기`, `내 Mac에서 실행` and `변수 받기` stop. See [21. Troubleshooting](#21-troubleshooting).

## 14. Menu and commands

These are the real commands behind the buttons. `<...>` is a value asked for in Terminal. **Folder** means a practice folder must be chosen; **Link** means `프로젝트 연결` must be done first. The numbers match the numbered menu.

**Start**

| No. | Button | What it does | Folder | Link | Words to type |
|---|---|---|---|---|---|
| 1 | 설치 경로 점검 (Check installation) | Checks for brew, git, node, npm, python3, docker, vercel (this kit does not need docker) | | | — |
| 2 | 실습 폴더 선택 (Choose folder) | Opens the Mac folder chooser | | | — |

**Install and account**

| No. | Button | Real command | Folder | Link | Words to type |
|---|---|---|---|---|---|
| 3 | Node.js 설치 (Install Node.js) | `brew install node@24` | | | `진행` |
| 4 | CLI 설치·업데이트 (Install or update CLI) | `npm install --global --prefix ~/.local/share/sodam-vercel vercel@latest` | | | `진행` |
| 5 | 버전 (Version) | `vercel --version` | | | `진행` |
| 6 | 로그인 (Log in) | `vercel login` | | | `진행` |
| 7 | 계정 확인 (Check account) | `vercel whoami` | | | `진행` |
| 8 | 로그아웃 (Log out) | `vercel logout` | | | `조회` → `진행` |
| 9 | 팀 목록 (List teams) | `vercel teams ls` | | | `진행` |
| 10 | 팀 바꾸기 (Switch team) | `vercel switch` | | | `조회` → `진행` |

**Project**

| No. | Button | Real command | Folder | Link | Words to type |
|---|---|---|---|---|---|
| 11 | 새 프로젝트 시작 (New project) | `vercel init` | ✔ | | `진행` |
| 12 | 프로젝트 연결 (Link project) | `vercel link` | ✔ | | `조회` → `진행` |
| 13 | 설정 받기 (Pull settings) | `vercel pull` | ✔ | ✔ | `조회` → `진행` |
| 14 | 내 Mac에서 실행 (Run on my Mac) | `vercel dev` | ✔ | | `진행` |
| 15 | 대시보드 열기 (Open dashboard) | `vercel open` | ✔ | | `진행` |

**Deployment management**

| No. | Button | Real command | Folder | Link | Words to type |
|---|---|---|---|---|---|
| 16 | 배포 목록 (List deployments) | `vercel ls` | ✔ | | `진행` |
| 17 | 상세 (Details) | `vercel inspect <deployment URL>` | ✔ | | `진행` |
| 18 | 빌드 기록 (Build log) | `vercel inspect <deployment URL> --logs` | ✔ | | `진행` |
| 19 | 실행 로그 (Runtime log) | `vercel logs <deployment URL>` | ✔ | | `진행` |
| 20 | 도움말 (Help) | `vercel --help` | | | `진행` |

**Environment and domain**

| No. | Button | Real command | Folder | Link | Words to type |
|---|---|---|---|---|---|
| 21 | 환경변수 목록 (List variables) | `vercel env ls` | ✔ | ✔ | `조회` → `진행` |
| 22 | 환경변수 추가 (Add variable) | `vercel env add <name>` | ✔ | ✔ | `조회` → `진행` |
| 23 | 변수 받기 (Pull variables) | `vercel env pull .env.local` | ✔ | ✔ | `조회` → `진행` |
| 24 | 도메인 목록 (List domains) | `vercel domains ls` | | | `조회` → `진행` |
| 25 | DNS 확인 (Check DNS) | `vercel dns ls <domain>` | | | `조회` → `진행` |

**Publish** (affects what is on the internet)

| No. | Button | Real command | Folder | Link | Words to type |
|---|---|---|---|---|---|
| 26 | 미리보기 배포 (Preview deployment) | `vercel deploy` | ✔ | ✔ | `조회` → `확인` |
| 27 | 운영 배포 (Production deployment) | `vercel deploy --prod` | ✔ | ✔ | `조회` → `확인` |
| 28 | 다시 배포 (Redeploy) | `vercel redeploy <deployment URL>` | ✔ | | `조회` → `확인` |
| 29 | 운영으로 승격 (Promote to production) | `vercel promote <deployment URL>` | ✔ | | `조회` → `확인` |
| 30 | 되돌리기 (Roll back) | `vercel rollback <deployment URL>` | ✔ | | `조회` → `확인` |
| 31 | 별칭 연결 (Set alias) | `vercel alias set <deployment URL> <domain>` | ✔ | | `조회` → `확인` |
| 32 | 도메인 추가 (Add domain) | `vercel domains add <domain>` | ✔ | | `조회` → `확인` |

**Delete** (hard to undo)

| No. | Button | Real command | Folder | Link | Words to type |
|---|---|---|---|---|---|
| 33 | 배포 삭제 (Delete deployment) | `vercel remove <deployment URL>` | ✔ | | `조회` → `확인` |
| 34 | 환경변수 삭제 (Delete variable) | `vercel env rm <name> <environment>` (environment: `production`, `preview`, `development`) | ✔ | ✔ | `조회` → `확인` |
| 35 | 도메인 삭제 (Delete domain) | `vercel domains rm <domain>` | | | `조회` → `확인` |
| 36 | 전용 CLI 제거 (Remove kit CLI) | `npm uninstall --global --prefix ~/.local/share/sodam-vercel vercel` | | | `제거` |

**Settings cleanup** (moves files to the Trash)

| No. | Button | Target | Folder | Link | Words to type |
|---|---|---|---|---|---|
| 37 | 전역 설정 정리 (Global settings) | `~/.vercel`, `~/Library/Application Support/com.vercel.cli`, `~/.local/share/com.vercel.cli` | | | folder name → `휴지통 이동` |
| 38 | 키트 연결 정리 (Kit link) | `.vercel` in the kit folder | | | folder name → `휴지통 이동` |
| 39 | 선택 폴더 연결 정리 (Chosen folder link) | `.vercel` in the practice folder | ✔ | | folder name → `휴지통 이동` |

**Help**

| No. | Button | What it does | Folder | Link | Words to type |
|---|---|---|---|---|---|
| 40 | 오류별 해결 방법 (Fixes by error) | Prints the list of error help in Terminal | | | — |

For the full meaning of each command, see the [official Vercel CLI documentation](https://vercel.com/docs/cli). The kit's own CLI is not connected to the `vercel` command of your Terminal automatically.

## 15. How it works

`시작.command` looks for Python 3.9 or later and runs `kit.py`. `kit.py` reads the list of buttons in `menu.json` and opens a small web screen that can be reached **only from this Mac**.

> If the diagrams below show up as code text, open this file somewhere that [supports Mermaid diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams), such as GitHub. Every diagram has the same content in words underneath.

### Diagram 1. How the kit starts

It shows which screen you get when you open `시작.command`.

```mermaid
flowchart TD
    S["Run 시작.command"] --> P{"Python 3.9 or later?"}
    P -- "No" --> X["Show a message and quit"]
    P -- "Yes" --> K["Run kit.py"]
    K --> T{"--terminal option?"}
    T -- "Yes" --> N["Numbered menu"]
    T -- "No" --> W{"Can a browser screen open?"}
    W -- "Yes" --> D["Button screen"]
    W -- "No" --> N
```

In words: ① Without Python 3.9 or later it shows a message and ends. ② Otherwise it runs `kit.py`. ③ With the `--terminal` option, or if a browser screen cannot be opened, you get the numbered menu; otherwise the button screen.

## 16. Workflow

### Diagram 2. From the start to the first deployment

The order a first-time user follows.

```mermaid
flowchart TD
    A["Unzip"] --> B["Give permission to run"]
    B --> C["Prepare Python and Node.js"]
    C --> E["Open 시작.command"]
    E --> F["Install or update CLI"]
    F --> G["Log in and check account"]
    G --> H["Choose practice folder"]
    H --> I["Link project"]
    I --> J["Preview deployment"]
    J --> K{"Happy with the result?"}
    K -- "No" --> L["Fix the files"]
    L --> J
    K -- "Yes" --> M["Production deployment"]
```

| Order | Step | Where it is explained |
|---|---|---|
| 1 | Unzip | [Chapter 8](#8-getting-the-kit) |
| 2 | Permission to run, Python, Node.js, CLI | [Chapter 9](#9-installation) |
| 3 | From login to preview deployment | [Chapter 10](#10-quick-start) |
| 4 | If something needs fixing, fix the files and preview again; when happy, deploy to production | [Chapter 13](#13-usage) |

## 17. Architecture

### Diagram 3. Parts of the system

It shows how the parts on your Mac connect to the parts on the internet.

```mermaid
flowchart TB
    subgraph MAC["My Mac"]
        U["User"]
        BR["Browser screen (dashboard.html)"]
        TM["Terminal"]
        KIT["kit.py"]
        MJ["menu.json"]
        TOOLS["Homebrew and npm"]
        VC["Vercel CLI"]
        DIR["Practice folder"]
    end
    subgraph NET["Internet"]
        PKG["Homebrew and npm repositories"]
        API["Vercel servers"]
    end
    DIR ~~~ PKG
    DIR ~~~ API
    U -- "Clicks a button" --> BR
    U -- "Types confirmation word" --> TM
    BR -- "Menu number (127.0.0.1)" --> KIT
    TM --> KIT
    MJ --> KIT
    KIT --> TOOLS
    KIT --> VC
    TOOLS --> PKG
    VC --> DIR
    VC --> API
```

| Part | Role |
|---|---|
| Browser screen (`dashboard.html`) | Shows buttons and status. Sends only the menu number. |
| Terminal | Takes confirmation words and values, and shows results. |
| `kit.py` | Turns a menu choice into a real command and checks it. |
| `menu.json` | The names and commands of the 40 buttons |
| Homebrew and npm | Install Node.js and the Vercel CLI. |
| Vercel CLI | Reads the practice folder and talks to the Vercel servers. |

## 18. Security and data flow

### Diagram 4. What travels for one button click

It shows who sends what to whom when a button is clicked.

```mermaid
sequenceDiagram
    actor User as User
    participant Browser as Browser screen
    participant Kit as kit.py
    participant CLI as Vercel CLI
    participant Server as Vercel servers
    User->>Browser: Clicks a button
    Browser->>Kit: Sends the menu number (127.0.0.1)
    Kit->>User: Asks for confirmation in Terminal
    User->>Kit: Types the confirmation word
    Kit->>CLI: Runs the command
    CLI->>Server: Request (with login information)
    Server-->>CLI: Result
    CLI-->>User: Shows the result in Terminal
    Browser->>Kit: Checks status (about every 2 seconds)
    Kit-->>Browser: Done or stopped
```

In words: the browser sends **only a menu number** to `kit.py`. A command starts only after the confirmation word is typed in Terminal. The Vercel CLI does the talking with the Vercel servers, and the full result appears only in Terminal.

### Diagram 5. Safety checks before a preview deployment

It shows which checks must pass after clicking `미리보기 배포` before anything is uploaded.

```mermaid
flowchart TD
    Q["Click preview deployment"] --> L{"Is it a linked folder?"}
    L -- "No" --> STOP["Stop"]
    L -- "Yes" --> V["Type 조회, account is checked"]
    V --> R{"Is there a project root file?"}
    R -- "No" --> STOP
    R -- "Yes" --> M{"Any secret files<br/>or symbolic links?"}
    M -- "Yes" --> STOP
    M -- "No" --> C["Read the notice and type 확인"]
    C --> Y{"Is the link information unchanged?"}
    Y -- "No" --> STOP
    Y -- "Yes" --> Z["Run vercel deploy"]
```

| Check | Passes when |
|---|---|
| Link information | The practice folder has a project ID in `.vercel/project.json` |
| Project root file | The top of the folder has one of `package.json`, `vercel.json`, `index.html`, `requirements.txt`, `pyproject.toml`, `next.config.js`, `go.mod` |
| Symbolic links | There is no symbolic link in the folder |
| Secret file names | None of these names (upper or lower case): `.env`, or starting with `.env.` · starting with `id_rsa`, `id_ed25519`, `credentials`, `service-account` or `service_account` · `.npmrc`, `.ssh` · ending in `.pem` `.key` `.p12` `.pfx` |

- The **inside** of `.git`, `node_modules`, `.next` and `.vercel` folders is not checked.
- **One exception:** `.env.local` at the top of the folder passes if it holds only what the Vercel CLI writes by itself (the header, the `# vercel-env-pull:` note listing variable names, and `VERCEL_OIDC_TOKEN`). A single other line stops it. The [Vercel CLI leaves `.env.local` out of uploads by default](https://vercel.com/docs/deployments/build-features). However, if `.vercelignore` or `.nowignore` has any rule containing `!` (whatever file it points at), this exception is not applied and the action stops, because such a rule could put `.env.local` back into the upload.
- `운영 배포` goes through all the same checks. `프로젝트 연결`, `설정 받기` and `내 Mac에서 실행` check the root file, symbolic links and secret file names. `설정 받기` also checks the link information.

### What the kit does not protect you from

- **It checks file names, not contents** (it reads a file only to confirm the `.env.local` exception above). A password or API key written inside a file such as `index.html` goes onto the internet as it is.
- `다시 배포`, `승격`, `되돌리기` and the delete actions do not check the folder; they only ask for the confirmation word.
- It does not prevent costs that may arise on Vercel.
- Moving files with settings cleanup does not revoke server permissions or Keychain entries.

### What is stored and sent

| Information | Where | Note |
|---|---|---|
| Vercel login token | `~/Library/Application Support/com.vercel.cli/auth.json` (CLI default) | Do not send it to anyone or show it on a shared screen. |
| Project link information and pulled settings | `.vercel/` in the practice folder | After `설정 받기` it may hold environment variable values. |
| Temporary token and variables | `.env.local` in the practice folder | May contain secrets. |
| Screen brightness choice | Browser storage | |
| Files you deploy | Vercel servers | The folder contents are uploaded. |
| Usage statistics | Vercel, Homebrew | Can be turned off in [Chapter 12](#12-settings). |

`kit.py` contains no code that sends information to the internet. Internet traffic comes from Homebrew, npm and the Vercel CLI. The kit's web screen opens only on `127.0.0.1` (this Mac) and checks the request origin and a secret value created anew each time.

## 19. Files and locations

### Kit folder

```text
vercel-kit/
├── .gitattributes
├── .gitignore
├── 시작.command
├── 터미널.command
├── kit.py
├── menu.json
├── dashboard.html
├── README.md
├── README.en.md
├── 사용안내.txt
├── 명령목록.txt
├── LICENSE
├── NOTICE
└── docs/
    └── images/
        └── dashboard.png
```

| File | Contents |
|---|---|
| `.gitignore` · `.gitattributes` | For GitHub upkeep (hidden in Finder) |
| `시작.command` | The file you double-click to start |
| `터미널.command` | Starts the numbered menu |
| `kit.py` | The kit itself |
| `menu.json` | Button names and commands |
| `dashboard.html` | How the button screen looks |
| `README.md` · `README.en.md` | This manual (Korean · English) |
| `사용안내.txt` · `명령목록.txt` | Short class notes and the command list (Korean) |
| `LICENSE` · `NOTICE` | Full license text and notices |
| `docs/images/` | Pictures for the manual |

### What appears on your Mac while using it

| Location | Contents |
|---|---|
| `~/.local/share/sodam-vercel/` | The kit's own Vercel CLI |
| `~/Library/Application Support/com.vercel.cli/` | Vercel login and settings |
| `<practice folder>/.vercel/` | Project link information, values pulled by `설정 받기` (may be secrets) |
| `<practice folder>/.env.local` | Token and pulled variables |
| `~/.Trash/Sodam-…` | Items moved by settings cleanup |

## 20. Test, build, distribute (developers and admins)

General users can skip this chapter.

- **Build:** there is no build step. No external Python packages are installed.
- **Automated tests:** the kit ships no test files.
- **Distribution:** the kit is not a program uploaded to a server; it is handed out as the ZIP file on GitHub Releases. The ZIP is made from the commit to be tagged with `git archive --format=zip --prefix=vercel-kit/`, which keeps the permission to run.
- **Updating GitHub:** nothing is pushed straight to `main`; make a branch and merge it with a pull request. Before pushing, use `git status` and `git ls-files` to check there is no `.env`, `.vercel/` or key file.

After changing something, check the syntax from the kit folder.

```bash
python3 -I -B -c "import pathlib; compile(pathlib.Path('kit.py').read_bytes(), 'kit.py', 'exec'); print('OK kit.py')"
python3 -I -B -c "import json; json.load(open('menu.json', encoding='utf-8')); print('OK menu.json')"
zsh -n 시작.command && zsh -n 터미널.command && echo "OK command"
```

The same checks as the first two lines passed in the environment where this document was written (Windows). The `zsh` line has to be checked on a Mac.

**Making the ZIP (on a Mac):** run inside the kit folder. It uses the Mac's `zip` to leave out hidden files (work logs, settings) and keep Korean file names and run permission. This command could not be run in the environment where this document was written.

```bash
zip -r -X ../vercel-cli-kit-mac.zip . -x ".*" "*/.*"
unzip -l ../vercel-cli-kit-mac.zip
```

Before handing it out, check that the list from the second command has no `.env`, `.vercel`, `.remember` and the like.

**Check list on a real Mac before class**

1. In a new Mac user account: unzip → permission → get past the first-run warning
2. `설치 경로 점검` → Node.js → CLI installation
3. Log in → check account (are the English messages visible in Terminal?)
4. Practice folder → link project → preview deployment
5. Log out → `전용 CLI 제거`

## 21. Troubleshooting

| Symptom or message | Cause | Fix |
|---|---|---|
| Double-click does nothing, "you don't have permission" | No run permission | [9-1](#9-1-give-permission-to-run) |
| "Unidentified developer" warning | macOS security check | [9-2](#9-2-if-a-security-warning-appears-on-first-run) |
| `Python 3.9 이상이 필요합니다.` (Python 3.9 or later needed) | Python missing or too old | [9-3](#9-3-check-python) |
| File names look garbled | Compressed in a way that does not keep Korean names | Get a ZIP compressed again on a Mac. |
| Browser screen does not open | Browser settings | Use `터미널.command` |
| Buttons are faded and do not click | An earlier action is still running, or the kit has stopped | Check Terminal. Type the confirmation word or wait for it to end; if the kit stopped, start it again. |
| `취소했습니다.` (Cancelled) | Wrong confirmation word | Type the requested Korean word exactly |
| `설치 메뉴를 먼저 확인하세요.` (Check the install menu first) | No Vercel CLI | `CLI 설치·업데이트` |
| `먼저 Node.js를 설치하세요.` (Install Node.js first) | npm not found (includes `nvm` installs) | [9-4](#9-4-prepare-nodejs-one-of-two-ways) |
| `Homebrew가 필요합니다.` (Homebrew needed) | No Homebrew | Install it (way A) and **restart the kit**, or install Node.js by way B |
| Installing Node.js takes forever | Built on an Intel Mac | Use way B |
| `홈 안에 별도로 만든 실습 폴더를 선택하세요. …` (Choose a separate folder inside your home) | You chose Home, Documents, Desktop or Downloads itself, the kit folder (inside or above), a hidden folder, Library (including iCloud Drive), or a folder outside your home | Make a new folder inside Documents and choose it. |
| `먼저 실습 폴더를 선택하세요.` (Choose a folder first) | No folder chosen | `실습 폴더 선택` |
| `먼저 실습 폴더를 대상 프로젝트에 연결하세요.` (Link the folder first) | No link information | `프로젝트 연결` |
| `프로젝트 루트 파일이 없습니다. …` (No project root file) | No first file at the top of the folder | Add `index.html` or similar, or choose the sub-folder made by `새 프로젝트 시작`, then run `프로젝트 연결`. |
| `민감 파일 의심 항목이 있습니다. …` (Possible secret file) | `.env`, key files and so on (an example's `.env.example` counts too); `.env.local` also counts if `.vercelignore` has a `!` rule | "Moving hidden files" below |
| `링크가 포함된 폴더입니다. …` (Folder contains a link) | A symbolic link is inside | Copy only the files into a new folder without links |
| `기존 .env.local 보호를 위해 중단했습니다.` (Stopped to protect .env.local) | `.env.local` holds other values | "Moving hidden files" below, then `변수 받기` |
| `중단 또는 실패 (number) · 터미널의 첫 오류와 대상 폴더를 확인하세요. …` (Stopped or failed) | The command itself failed | Read **the English error in Terminal**. The screen does not show the detailed cause. |
| `중단 또는 실패 (1) · …` after pressing Cancel in the folder chooser | The choice was cancelled | This is normal. Click `실습 폴더 선택` again. |
| Login expired, `401` | Login information expired | `로그인` again |
| Team cannot be determined (`scope`) | No team selected | `팀 목록` → `팀 바꾸기` |
| "Terminal would like to access files in your Documents folder" | macOS permission check (may appear) | **Allow**, if you trust the kit |

**Moving hidden files:** open the practice folder in Finder and press `Command + Shift + .` to see files that start with `.`. Move the file in question **outside** the practice folder. Never send anyone a file that holds secrets. Moving the file does not change the environment variables saved on Vercel.

The "causes and fixes by error" section at the bottom of the screen also contains entries for other tools (Docker, Supabase).

## 22. FAQ

**Q. Does it cost money?**
The kit and the programs you install are free. The Vercel service depends on the plan. See [Chapter 5](#5-supported-environment-and-cost).

**Q. May I use it at a company or in a paid course?**
The kit code may be used under the Apache-2.0 terms. However, the Vercel **Hobby plan is for personal, non-commercial use**, so commercial deployment needs a paid plan. See [Chapter 24](#24-legal-copyright-license-and-commercial-use).

**Q. Can I use it on Windows?**
No. This kit is for macOS only.

**Q. I already have the Vercel CLI installed.**
The kit uses the CLI in its own folder first. It does not change your existing installation. Login information is shared, as both use the same location.

**Q. Is there an English screen?**
No. The screen and messages are in Korean. The Vercel CLI's questions and results are in English.

**Q. How do I remove everything?**
`로그아웃` → `전용 CLI 제거` → `전역 설정 정리` if wanted → move the kit folder to the Trash. The kit does not remove Node.js, Python or Homebrew. `.vercel/` and `.env.local` in the practice folder and the `~/.local/share/sodam-vercel/` folder may remain; move them to the Trash in Finder if you wish.

**Q. How do I take a site down?**
Use `배포 삭제`. It is hard to undo, so check the address carefully.

## 23. Changes

<details>
<summary><b>2026-12-28 — v1.0.0, first release: manual added, two behaviour problems fixed</b> (click to open)</summary>

- Added `README.md`, `README.en.md` and a screen image (`docs/images/dashboard.png`)
- **Fix 1:** results and follow-up questions that the Vercel CLI shows in Terminal were hidden. Account check, deployment list, the question before deleting a domain and others could be invisible.
  - What changed: when a command fails, the status box now shows only a general message; read the detailed cause in the English text in Terminal.
- **Fix 2:** the `.env.local` created by `프로젝트 연결` or `변수 받기` stopped later actions such as `미리보기 배포`. A file holding only what the CLI writes by itself now passes; it stops if there are other values or if `.vercelignore` or `.nowignore` has a `!` rule.
- Both fixes are in `kit.py` and were compared before and after in simulated runs with stand-in tools.
- Removed sentences meant for other tools from `사용안내.txt` and `명령목록.txt`, put the kit on GitHub for the first time and made the `v1.0.0` release.
- History before it was put on GitHub cannot be verified.

</details>

## 24. Legal, copyright, license and commercial use

> This chapter is a plain explanation for reference and is not legal advice. No legal effect is guaranteed and responsibility for use lies with the user. Have a lawyer check before distributing commercially.

### License of this kit

- **License:** Apache License 2.0 (SPDX: `Apache-2.0`). Full text in [LICENSE](LICENSE), notices in [NOTICE](NOTICE)
- **Copyright:** © 2026 SoDam AI Studio
- **Scope:** the code, screens, manuals and screen images made for this kit
- **You may:** use, modify, redistribute and use it commercially
- **You must:** pass on `LICENSE` and the copyright notices when redistributing, keep the contents of `NOTICE`, and mark files you have changed. No trademark rights are granted. It is provided "as is" without warranty. The exact terms in [LICENSE](LICENSE) prevail.

### External programs used with it

The programs below are **not in the ZIP**; you install them yourself. Each has its own license. The kit contains no external code, font or image files, so there is no separate `THIRD_PARTY_NOTICES` file.

| Program | License |
|---|---|
| Python | [PSF License](https://docs.python.org/3/license.html) |
| Node.js | [MIT, plus licenses of bundled components](https://github.com/nodejs/node/blob/HEAD/LICENSE) |
| npm | [Artistic License 2.0](https://github.com/npm/cli/blob/HEAD/LICENSE) |
| Homebrew | [BSD 2-Clause](https://github.com/Homebrew/brew/blob/HEAD/LICENSE.txt) |
| Vercel CLI | [Apache-2.0](https://github.com/vercel/vercel/blob/HEAD/LICENSE) |

### Commercial use

| Subject | Commercial use |
|---|---|
| This kit's code and manuals | Allowed (follow the Apache-2.0 terms) |
| The external programs above | According to each license |
| Vercel service, Hobby plan | **Not allowed.** The [terms](https://vercel.com/legal/terms) permit only personal or non-commercial use. |
| Vercel paid plans | According to Vercel's terms |
| Text, images and fonts of the website you upload | You must check the rights yourself. |

### Trademarks

`Vercel` is a trademark of Vercel Inc. Apple, Mac, macOS, Node.js, Python, Homebrew and other names are trademarks of their owners. This kit uses the names to describe the services concerned.

[Vercel's brand guidelines](https://vercel.com/geist/brands) say not to use Vercel marks in the name of a product or service, and to obtain prior written permission for other uses. This kit's name contains "Vercel" and no permission has been confirmed. **Whether this use is allowed is not settled (legal review needed), and Vercel may ask for the name to be changed or the publication stopped.** Review the name and wording before you distribute a changed copy or sell it.

### Personal information

The kit itself does not collect or send personal information. Information processed during login, deployment and usage statistics is covered by the [Vercel privacy notice](https://vercel.com/legal/privacy-notice). If students create accounts in a class, check the applicable privacy rules and the minimum sign-up age first.
