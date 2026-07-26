# 🎓 AI Teaching Assistant – SB4HSS FY26-27

> **IBM SkillsBuild for High School Students** – AI-powered task planner for Indian high school teachers.

## Overview

This Streamlit web application helps high school teachers leverage AI for their daily work. It is built on the **SB4HSS FY26-27 Program-Based Learning** knowledge base containing:

- 📋 **3-component program framework** (Self-Paced Learning + Workshop + Virtual Sessions)
- 🧠 **20 AI use-case scenarios** for classroom productivity
- 🎯 **6 virtual training session topics** with IBM SkillsBuild credentials

Teachers describe their teaching task in plain language, and the AI agent creates a **detailed action plan** with:
- Step-by-step instructions
- Ready-to-use AI prompts
- Time estimates
- Relevant IBM SkillsBuild credential recommendations

---

## Features

| Feature | Description |
|---|---|
| 💬 AI Task Planner | Chat-based AI agent that plans any teacher task |
| 📚 AI Scenarios Library | Browse 20 real classroom AI use-cases |
| 🎯 Virtual Training Sessions | 6 session topics with linked credentials |
| 🏗️ Program Framework | Full SB4HSS framework reference |
| ⚡ Quick Starters | Pre-built task templates for common teacher needs |

---

## 🚀 Quick Start (Windows)

### Option A – Double-click
1. Double-click **`run_app.bat`**
2. Enter your [Google Gemini API Key](https://aistudio.google.com/app/apikey) in the sidebar
3. Start planning!

### Option B – Manual
```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

---

## 🌐 Live Deployment (Streamlit Cloud)

The app is deployed at:
**https://ai-teaching-assistant-sb4hss.streamlit.app**

### Deploy your own instance:
1. Push this repository to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo → Select `app.py`
4. Add your Gemini API key to **Secrets** as:
   ```toml
   GEMINI_API_KEY = "AIza..."
   ```
5. Click **Deploy**

---

## 🔑 API Key Setup

Get a **free** Google Gemini API key:
1. Go to [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API key"
4. Paste it in the sidebar of the app

---

## 📁 Project Structure

```
AIinEducation_HS/
├── app.py                          ← Main Streamlit application
├── kb.py                           ← Knowledge base (extracted from XLSX)
├── requirements.txt                ← Python dependencies
├── run_app.bat                     ← Windows launcher (double-click to run)
├── README.md                       ← This file
├── .streamlit/
│   └── config.toml                 ← Streamlit theme configuration
└── SB4HSS FY26-27 PBL for BEd and Teacher.xlsx  ← Source knowledge base
```

---

## 🧑‍🏫 Sample Tasks to Try

- *"Create a lesson plan for Class 9 Science on Force & Motion with activities"*
- *"Write 20 MCQs for Class 8 Maths – Fractions with answer key"*
- *"Draft a parent WhatsApp message about upcoming exams"*
- *"Plan a 3-day remedial session for students weak in Algebra"*
- *"Generate 5 ATL project ideas related to water conservation"*
- *"Create evaluation rubric for Class 10 group project"*

---

## 🏆 IBM SkillsBuild Credentials Referenced

1. AI Literacy
2. Getting Started with Generative AI
3. Generative AI Essentials: Using LLMs to Work with Data
4. Cybersecurity Fundamentals
5. Enterprise Design Thinking Practitioner
6. Team Essentials for Designing AI Solutions
7. Digital Literacy

---

*Built with ❤️ for Indian High School Teachers | Powered by Google Gemini 2.0 | IBM SkillsBuild FY26-27*
