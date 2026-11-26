# 👵👴 SeniorBank – Safe & Accessible Banking for Everyone

[![React](https://img.shields.io/badge/React-19.2.3-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.9.3-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Vite](https://img.shields.io/badge/Vite-7.2.4-646CFF?style=for-the-badge&logo=vite&logoColor=white)](https://vitejs.dev/)
[![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-v4-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![Framer Motion](https://img.shields.io/badge/Framer_Motion-12.38-FF0055?style=for-the-badge&logo=framer&logoColor=white)](https://www.framer.com/motion/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

> **SeniorBank** is a modern, elderly-friendly digital banking web application crafted specifically to dismantle digital barriers for senior citizens. By combining oversized high-contrast interfaces, reassuring audio narration, hands-free multilingual voice assistance, live webcam face recognition, and one-tap video support with a dedicated senior banker, SeniorBank makes digital finance stress-free, dignifying, and accessible to everyone.

---

## 📑 Table of Contents

- [1. Project Title](#1-project-title)
- [2. Project Overview](#2-project-overview)
- [3. Problem Statement](#3-problem-statement)
- [4. Objectives](#4-objectives)
- [5. Key Features](#5-key-features)
- [6. Technology Stack](#6-technology-stack)
- [7. Project Architecture](#7-project-architecture)
- [8. Folder Structure](#8-folder-structure)
- [9. Installation Requirements](#9-installation-requirements)
- [10. Installation and Setup Instructions](#10-installation-and-setup-instructions)
- [11. How to Run the Project](#11-how-to-run-the-project)
- [12. Screenshots Section](#12-screenshots-section)
- [13. Future Enhancements](#13-future-enhancements)
- [14. Advantages](#14-advantages)
- [15. Contributing Guidelines](#15-contributing-guidelines)
- [16. License](#16-license)

---

## 1. Project Title

**SeniorBank – Safe Banking for Everyone**  
*Empowering Senior Citizens with Confident, Voice-Guided, and Accessible Digital Financial Freedom.*

---

## 2. Project Overview

Digital banking is ubiquitous, yet millions of elderly individuals and visually challenged citizens struggle with complex user journeys, microscopic text, overwhelming clutter, and technical jargon. **SeniorBank** is designed from the ground up to solve these accessibility hurdles.

SeniorBank replaces complex multi-tier menus with a single-purpose, highly tactile interface. Built with a warm, eye-comfort background (`#FFF8F0`), deep teal accents (`#0f766e`), and high-contrast typography, the application minimizes visual fatigue while maximizing readability. Every major action is accompanied by **slow, crystal-clear spoken voice prompts (0.7x speed)** via the native Web Speech API. Seniors can complete money transfers, settle 7 categories of utility bills, speak directly with an intelligent voice assistant in **10 global languages**, simulate biometric verification with real camera Face ID or fingerprint scanning, and connect directly to a dedicated banker ("Lisa Martinez") via video or audio call simulation.

---

## 3. Problem Statement

Modern fintech and mobile banking applications suffer from critical accessibility gaps:

1. **Cognitive Overload & Visual Clutter**: Commercial banking apps bombard users with credit card promotions, investment banners, complex menus, and tiny text, causing anxiety and hesitation among elderly users.
2. **Motor & Vision Limitations**: Decreased motor dexterity (tremors, arthritis) makes small touch targets hard to tap. Diminishing eyesight (presbyopia, cataracts) renders standard interface contrast unreadable.
3. **Anxiety Around Financial Security**: Fear of tapping the wrong button or transferring money to the wrong account leads many seniors to avoid digital banking entirely or rely on relatives.
4. **Language & Literacy Barriers**: Many seniors prefer their native mother tongue over English or banking terminology, requiring natural multi-dialect spoken guidance.
5. **Lack of Human Reassurance**: Automated IVR bots and buried help links leave seniors stranded when they require human guidance.

---

## 4. Objectives

The core objectives of the SeniorBank project include:

- **Dismantle the Digital Divide**: Enable senior citizens to independently check account balances, pay bills, and transfer funds without fear or assistance.
- **Implement Multi-Sensory Guidance**: Pair every visual state with clear auditory feedback using Web Speech synthesis calibrated at a gentle 0.7x rate.
- **Provide Multilingual Accessibility**: Offer instant real-time translation and voice guidance across 10 international and regional languages (English, Hindi, Telugu, Spanish, Chinese, French, Arabic, Portuguese, Russian, Japanese).
- **Deliver Reassuring Multimodal Authentication**: Introduce accessible biometric authentication flows (simulated Face ID using real webcam video streaming and animated Fingerprint verification).
- **Simulate Accessible Customer Support**: Offer a dedicated, one-tap connection to an empathetic human banker through simulated video and voice calls.
- **Zero-Friction Prototype Deployment**: Run completely client-side in any modern browser without complex database setup or backend dependencies for seamless testing and demonstration.

---

## 5. Key Features

Every feature listed below is **fully implemented** in the application codebase:

### 🔐 1. Multi-Method Accessible Authentication (`LoginScreen`)
- **Phone & 4-Digit PIN**: High-contrast, sanitized numeric keypad inputs with show/hide PIN toggle (`Eye` / `EyeOff`).
- **Face ID Biometric Login**: Integrates the browser's `navigator.mediaDevices.getUserMedia` API to stream real-time camera video with an animated emerald scanning reticle and voice instructions.
- **Fingerprint Biometric Login**: Interactive SVG animated radial progress bar simulating biometric verification.
- **Global Language Selector**: Quick language dropdown on the login screen with native names and flag emojis.
- **Trust Badges**: Displays NPCI Certified and 256-bit Bank Grade Security credentials to build user confidence.

### 💳 2. High-Contrast Financial Dashboard (`HomeScreen`)
- **Prominent Balance Display**: Extra-large Indian Rupee balance card (`₹24,789`) with high contrast against a gradient teal background.
- **Automatic Voice Greeting**: Announces the user's available balance through text-to-speech upon entering the home screen.
- **Large Action Buttons**: 3 oversized action tiles (Transfer Money, Pay Bills, Voice Help) with intuitive color coding and touch-safe dimensions (>56px).
- **Social Proof Trust Banner**: Reassures users with "Trusted by millions", 4.9★ rating, and senior avatar badges.
- **Recent Transactions Feed**: Visual transaction history with colored badges (Pension credit, utility debits) and clear date tags.

### 💸 3. Simplified Fund Transfer (`PayScreen`)
- **2-Field Transfer Form**: Focused input flow requiring only recipient identity and transfer amount.
- **Biometric Authorization Choice**: Allows the user to select between Face ID or Fingerprint authorization for confirming transactions.
- **Live Biometric Verification Overlay**: Executes real-time camera face scan or fingerprint animation before releasing payment.
- **Transaction Receipt Card**: High-visibility confirmation screen displaying success state, amount sent, and recipient name with a prominent "Done" action.

### 💡 4. Seven-Category Utility Bill Payment (`BillsScreen`)
- **Visual Category Grid**: 7 dedicated bill payment tiles with high-contrast color markers:
  - ⚡ **Electricity** (Amber)
  - 💧 **Water** (Sky Blue)
  - 🔥 **Gas** (Orange)
  - 📶 **Internet** (Indigo)
  - 📱 **Mobile Recharge** (Violet)
  - 🛡️ **Insurance** (Emerald)
  - 🩺 **Medical / Pharmacy** (Rose)
- **Guided Bill Input**: Consumer ID and bill amount inputs paired with voice prompts.
- **Biometric Payment Seal**: Complete bill payment authorization via Face ID or Fingerprint verification.

### 🎙️ 5. Multilingual Voice Assistant (`AssistantScreen`)
- **Speech-to-Text (STT)**: Utilizes browser `webkitSpeechRecognition` / `SpeechRecognition` with multi-language locale support (`speechLangs`).
- **Text-to-Speech (TTS)**: Utters responses slowly and clearly (0.7x speed) in the selected language.
- **Intelligent Keyword Parser**: Matches user queries across all 10 languages for common intents:
  - *Balance inquiry* (e.g., "Check balance", "బ్యాలెన్స్", "बैलेंस", "saldo")
  - *Recent transactions* (automatically redirects to the Home feed)
  - *Bill payments* (automatically prepares bill payment flow for electricity, water, gas, etc.)
  - *Money transfer* (automatically guides user to the Pay screen)
- **Interactive Chat Interface**: Displays user speech transcript, bot responses, animated typing indicator dots, and clickable quick-command chips.

### 👩‍💼 6. Dedicated Senior Banker Video & Voice Call (`CallOverlay`)
- **Human Touch Reassurance**: Features dedicated banker "Lisa Martinez – Senior Banker, Available Now".
- **Simulated Video Call**: Fullscreen video call overlay with simulated remote video feed, self-view thumbnail, active call timer, microphone mute toggle, and hang-up control.
- **Simulated Voice Call**: Audio call interface featuring animated multi-frequency waveform visualizers, active call timer, and responsive controls.
- **Support & Emergency Helpline**: One-touch quick dialers for customer care and emergency financial support.

### 🌐 7. 10-Language Internationalization & Localization (`translations.ts`)
- Complete dictionary translations supporting **10 languages**:
  1. 🇺🇸 **English** (`en`)
  2. 🇮🇳 **Hindi** (`hi`)
  3. 🇮🇳 **Telugu** (`te`)
  4. 🇪🇸 **Spanish** (`es`)
  5. 🇨🇳 **Chinese** (`zh`)
  6. 🇫🇷 **French** (`fr`)
  7. 🇸🇦 **Arabic** (`ar`)
  8. 🇧🇷 **Portuguese** (`pt`)
  9. 🇷🇺 **Russian** (`ru`)
  10. 🇯🇵 **Japanese** (`ja`)
- Dynamic real-time switching without page reload, syncing all UI strings and speech synthesis accents.

### ⚙️ 8. Accessibility & Audio Controls (`MoreScreen`)
- **Voice Guidance Toggle**: Master switch to turn auditory prompts ON or OFF at any time.
- **Speech Speed Tuning**: Hardcoded slow cadence (0.7x) to aid elderly users with auditory processing delays.
- **Safe Area Inset Handling**: Custom utility classes (`pb-safe`, `h-safe-top`) for seamless mobile notch and navigation bar compliance.

---

## 6. Technology Stack

### Frontend & Core Technologies
| Technology | Version | Purpose in Project |
| :--- | :--- | :--- |
| **React** | `19.2.3` | Core UI component hierarchy, lifecycle hooks, and reactive UI state |
| **TypeScript** | `5.9.3` | Strong static typing for translations, screens, transactions, and props |
| **Vite** | `7.2.4` | Ultra-fast development server, HMR, and optimized production bundler |
| **Tailwind CSS** | `4.1.17` | Utility-first CSS framework providing responsive layout and color palettes |
| **@tailwindcss/vite** | `4.1.17` | Vite plugin for seamless Tailwind CSS v4 compilation |
| **Framer Motion** | `12.38.0` | Fluid animations, biometric scanning transitions, modals, and screen slides |
| **Lucide React** | `1.8.0` | Crisp, scalable icon library for high-visibility UI action buttons |
| **clsx & tailwind-merge** | `2.1.1` / `3.4.0` | Safe dynamic className merging via custom `cn()` utility |
| **vite-plugin-singlefile** | `2.3.0` | Bundles entire application into a self-contained single HTML file |

### Web Platform APIs (Native)
| Web API | Implementation Details |
| :--- | :--- |
| **Web Speech API (`SpeechSynthesis`)** | Natural text-to-speech voice guidance with calibrated rate (`0.7`) and locale selection |
| **Web Speech API (`SpeechRecognition`)** | Hands-free speech-to-text recognition in the Voice Assistant screen |
| **MediaDevices API (`getUserMedia`)** | Real-time webcam feed access inside the Face ID biometric verification modal |

### Architecture & Data Layer
- **Architecture**: Single Page Application (SPA) with pure client-side state machine.
- **Data Persistence**: In-memory state with mock transactions and mock biometric validation (no external database server required to run or test).

---

## 7. Project Architecture

The architecture illustrates the unidirectional data flow, component hierarchy, and Web API integration points:

```
                      +------------------------------------------+
                      |               index.html                 |
                      +------------------------------------------+
                                           |
                                           v
                      +------------------------------------------+
                      |              src/main.tsx                |
                      +------------------------------------------+
                                           |
                                           v
+=====================================================================================+
|                                    src/App.tsx                                      |
|  - Root State: authScreen, screen, lang, voiceOn                                    |
|  - Hooks: useVoice(lang) -> SpeechSynthesis                                        |
|  - Data: translations[lang], MOCK_TRANSACTIONS                                      |
+=====================================================================================+
          |                                                       |
          | (if unauthenticated)                                  | (if authenticated)
          v                                                       v
+------------------------+                             +------------------------+
|      LoginScreen       |                             |       Navigation       |
| - Phone & PIN Form     |                             | - Bottom Navigation Bar|
| - Language Switcher    |                             | - Safe-area handling   |
| - Face/Fingerprint IDs |                             +------------------------+
+------------------------+                                         |
          |                                                        |
          +-----------------------------+--------------------------+
                                        |
                +-----------------------+-----------------------+-----------------------+
                |                       |                       |                       |
                v                       v                       v                       v
      +-------------------+   +-------------------+   +-------------------+   +-------------------+
      |    HomeScreen     |   |     PayScreen     |   |    BillsScreen    |   |  AssistantScreen  |
      | - Balance Card    |   | - Send Money Form |   | - 7 Utility Types |   | - Speech Recog.   |
      | - Quick Actions   |   | - Recipient Input |   | - Consumer ID     |   | - Multilingual AI |
      | - Social Proof    |   | - Amount in INR   |   | - Amount Entry    |   | - Voice Prompts   |
      | - Recent Activity |   | - Biometric Auth  |   | - Biometric Auth  |   | - Suggested Chips |
      +-------------------+   +-------------------+   +-------------------+   +-------------------+
                                                                                        |
                                                                                        v
                                                                              +-------------------+
                                                                              |    MoreScreen     |
                                                                              | - Language Picker |
                                                                              | - Voice Toggle    |
                                                                              | - Lisa Martinez   |
                                                                              |   (Video/Voice)   |
                                                                              | - Helpline/Logout |
                                                                              +-------------------+
                                                                                        |
                                         +----------------------------------------------+
                                         |
                                         v
                     +=======================================+
                     |          Overlays & Modals            |
                     | - FaceIDOverlay (Webcam getUserMedia) |
                     | - FingerprintOverlay (Animated SVG)   |
                     | - CallOverlay (Video/Voice with timer)|
                     +=======================================+
```

---

## 8. Folder Structure

```
elderly_bank/
├── index.html                   # HTML entry point with viewport and title configurations
├── package.json                 # Project dependencies, scripts, and build metadata
├── package-lock.json            # Deterministic lockfile for all npm package versions
├── tsconfig.json                # TypeScript compiler configuration (ESNext, React JSX)
├── vite.config.ts               # Vite bundler configuration with Tailwind and Singlefile plugins
├── src/
│   ├── main.tsx                 # React DOM root initialization with StrictMode
│   ├── index.css                # Global stylesheet with Tailwind imports and safe-area utilities
│   ├── App.tsx                  # Main application containing all screens, modals, and logic
│   ├── translations.ts          # Comprehensive 10-language translation dictionary & voice codes
│   └── utils/
│       └── cn.ts                # Reusable class merging helper (clsx + tailwind-merge)
└── README.md                    # Detailed documentation and project manual
```

### Key File Responsibilities
- **`src/App.tsx`**: Contains the state machine managing active views (`home`, `pay`, `bills`, `assistant`, `more`), authentication views (`login`, `otp`, `fingerprint`, `face`, `app`), speech synthesis hooks, and modal dialogs.
- **`src/translations.ts`**: Centralized multi-lingual repository providing synchronized localized strings, language flags, and speech synthesis locale identifiers for all 10 languages.
- **`src/utils/cn.ts`**: Merges Tailwind utility classes cleanly, resolving conflicts dynamically.
- **`vite.config.ts`**: Configures React compilation, `@tailwindcss/vite` styling, `@/` path aliasing, and `viteSingleFile` for producing standalone deployable files.

---

## 9. Installation Requirements

Before setting up the project, ensure your environment meets the following requirements:

- **Node.js**: `v18.0.0` or higher (`v20.x` LTS recommended)
- **npm**: `v9.0.0` or higher (bundled with Node.js)
- **Browser**: Any modern browser supporting the **Web Speech API** and **Webcam Access** (Google Chrome, Microsoft Edge, Brave, Safari, or Mozilla Firefox).
  > 💡 *Note: For the best Speech Recognition experience, Google Chrome or Microsoft Edge is recommended.*

---

## 10. Installation and Setup Instructions

Follow these step-by-step instructions to get the application running on your local machine:

### Step 1: Clone the Repository
```bash
git clone https://github.com/thrxddy/elderly-banking-app-improvementss.git
cd elderly-banking-app-improvementss
```

### Step 2: Install Node Dependencies
Run the installation command to fetch all required packages:
```bash
npm install
```

### Step 3: Verify Installation
Verify that all packages and peer dependencies are resolved without errors:
```bash
npm list --depth=0
```

---

## 11. How to Run the Project

### Running in Development Mode
To launch the live development server with Hot Module Replacement (HMR):
```bash
npm run dev
```
Once started, open your browser and navigate to:
```
http://localhost:5173
```

### Building for Production
To generate a production-ready, highly optimized build:
```bash
npm run build
```
The output will be placed in the `dist/` directory.

### Previewing the Production Build
To preview the production build locally:
```bash
npm run preview
```

---

## 12. Screenshots Section

| Screen / Feature | Description | Placeholder |
| :--- | :--- | :---: |
| **Login & Biometrics** | High-contrast login with phone, 4-digit PIN, language selection, and live webcam Face ID scanner. | ![Login & Biometrics](https://via.placeholder.com/600x350/0f766e/ffffff?text=Login+%26+Biometrics+Screen) |
| **Home Dashboard** | Prominent balance display (`₹24,789`), voice welcome prompt, quick actions, and recent activity. | ![Home Dashboard](https://via.placeholder.com/600x350/0d9488/ffffff?text=Home+Dashboard+Screen) |
| **Money Transfer** | Simple recipient and amount entry with biometric authorization selection. | ![Transfer Money](https://via.placeholder.com/600x350/f59e0b/ffffff?text=Money+Transfer+Screen) |
| **Utility Bill Payments** | 7 colorful utility categories with guided consumer number and amount inputs. | ![Bill Payments](https://via.placeholder.com/600x350/e11d48/ffffff?text=Utility+Bills+Payment+Screen) |
| **Voice Banking Assistant** | Interactive multilingual voice chat with real-time speech-to-text transcription. | ![Voice Assistant](https://via.placeholder.com/600x350/7c3aed/ffffff?text=Voice+Banking+Assistant) |
| **Banker Video Call** | One-tap live video call simulation with Senior Banker Lisa Martinez. | ![Banker Support](https://via.placeholder.com/600x350/1e293b/ffffff?text=Video+Support+Call+Overlay) |

---

## 13. Future Enhancements

The following roadmap items represent planned capabilities for future versions:

- [ ] **Real Backend API & Database**: Integration with Node.js / Express backend and PostgreSQL database with encrypted audit trails.
- [ ] **Live Payment Gateway & UPI Integration**: Real UPI / NPCI simulator and banking gateway hooks for real-money transactions.
- [ ] **Hardware WebAuthn FIDO2 Biometrics**: Upgrading simulated biometric overlays to authentic hardware security keys and fingerprint sensors.
- [ ] **Caregiver Companion Mode**: A secondary read-only portal allowing designated family members to receive payment alerts and prevent fraud.
- [ ] **AI-Powered LLM Financial Advisor**: Upgrading the voice assistant to a local or cloud LLM for open-ended conversational financial advice.
- [ ] **Offline Progressive Web App (PWA)**: Adding service workers and caching for reliable usage in low-connectivity rural regions.

---

## 14. Advantages

1. **High Inclusivity & Independence**: Eliminates reliance on tech-savvy family members by enabling seniors to manage finances independently.
2. **Reduced Cognitive Load**: Clear layouts, absence of intrusive advertisements, and step-by-step confirmation dialogues eliminate confusion.
3. **Multimodal Accessibility**: Visual, tactile, and auditory feedback channels accommodate varying sensory impairments.
4. **Tremor-Safe Ergonomics**: Large tap surfaces (>50px) and wide spacing prevent accidental taps caused by motor tremors.
5. **No Complicated Setup**: Runs straight out of the box in standard web browsers with zero external database configuration.

---

## 15. Contributing Guidelines

Contributions are welcome! To contribute to SeniorBank:

1. **Fork the Repository** on GitHub.
2. **Create a Feature Branch**:
   ```bash
   git checkout -b feature/accessible-feature-name
   ```
3. **Commit Your Changes**:
   ```bash
   git commit -m "feat: Add high-contrast utility bill reminder"
   ```
4. **Push to Your Branch**:
   ```bash
   git push origin feature/accessible-feature-name
   ```
5. **Open a Pull Request** describing your changes and accessibility considerations.

---

## 16. License

This project is licensed under the **MIT License**. You are free to inspect, modify, distribute, and build upon this project for educational, personal, or commercial purposes.

---

<p align="center">
  Made with ❤️ for Senior Citizens everywhere.
</p>
