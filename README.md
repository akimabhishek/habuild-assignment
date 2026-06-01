# Habuild Product Strategy & AI Automation

## Problem Statement
Habuild aims to transition from a broadcast-led yoga model to an interactive, AI-assisted personalized health journey. The core challenges include:
- **Form & Posture:** Lack of individual instructor feedback in scaled live/recorded sessions.
- **Screen Limitations ("Confusion of the Screen"):** Users struggle with small mobile screens, often breaking posture to view the instructor.
- **Churn & Drop-offs:** Reactive rather than proactive retention strategies, leading to silent user drop-offs.

## Process
To address these challenges, we executed an end-to-end product strategy and technical implementation:

1. **Audio Extraction & Transcription Pipeline:** 
   - Developed a Python script (`transcribe.py`) leveraging `FFmpeg` to extract audio from video sessions.
   - Utilized OpenAI's `Whisper` ML model running concurrently on the CPU to generate highly accurate transcripts of the sessions.
   - Integrated hallucination checks and repetition penalties.
2. **Strategy Generation:** 
   - Drafted a comprehensive growth strategy (`strategy_draft.md`) focusing on AI Call-Bots for proactive retention, Runtime Computer Vision for posture correction, GenAI WhatsApp feedback, and Connected TV (CTV) nudges.
3. **Interactive Prototyping:** 
   - Built a standalone HTML prototype (`index.html`) demonstrating distinct UI views for both End Users (posture correction overlay, CTV nudge) and Instructors/Admins (Predictive ML Churn dashboard).
4. **Presentation:**
   - Created an interactive HTML presentation (`presentation.html`) using Reveal.js to communicate the executive summary, observations, and modern AI/ML implementations.

## Technology Used
- **Python (concurrent.futures, subprocess)**
- **FFmpeg** for audio extraction
- **OpenAI Whisper (Edge ML)** for offline transcription
- **HTML/CSS/JS** with **Reveal.js** and **Lucide Icons** for interactive UI prototypes
- **Git & GitHub Pages** for deployment and hosting

## Hosted Demo
You can view the interactive product dashboard demo here:
[View Product Demo](https://akimabhishek.github.io/habuild-assignment/)

*(Note: If the link returns a 404, GitHub Pages might still be building the site or needs to be enabled in the repository settings under Settings > Pages > Branch: main).*
