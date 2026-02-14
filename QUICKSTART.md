# 🦚 Thaikilavi - Quick Start Guide

## ⚡ 5-Minute Setup

### Step 1: Install Dependencies (2 minutes)

```bash
cd thaikilavi
python -m venv venv

# Windows:
venv\Scripts\activate

# Install:
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
```

### Step 2: Get FREE API Key (1 minute)

1. Visit: https://build.nvidia.com/
2. Sign up (no credit card needed!)
3. Click "Get API Key"
4. Copy key (starts with `nvapi-`)

### Step 3: Configure (1 minute)

```bash
copy .env.example .env
notepad .env
```

Edit:
```
NVIDIA_API_KEY=nvapi-YOUR-ACTUAL-KEY-HERE
USER_NAME=Your Name
USER_CURRENT_AGE=28
USER_TARGET_AGE=90
```

### Step 4: Initialize (30 seconds)

```bash
python scripts\init_db.py
# Type: yes
```

### Step 5: Run (30 seconds)

**Terminal 1:**
```bash
python -m uvicorn backend.main:app --reload
```

**Terminal 2:**
```bash
venv\Scripts\activate
streamlit run app.py
```

**Open:** http://localhost:8501

## ✅ You're Ready!

Now you can:
1. 🎤 Record audio about your day
2. 📊 See it analyze across all 5 dimensions
3. 📝 Get daily comprehensive feedback
4. 🎯 Track your life goals on age timeline

## 🎤 Try It Now!

Record or upload an audio saying:

> "Today I worked 8 hours on my project, feeling good about my progress. Did a 30-minute run this morning. Spent $25 on lunch which was worth it. I'm 28 now and want to master AI by age 30 - feeling on track!"

Watch Thaikilavi automatically:
- ⏰ Add 8 hours to work time
- 😊 Detect "feeling good" mood
- 💪 Log 30-min run
- 💰 Track $25 expense
- 🎯 Link to your "master AI by 30" goal

Then get feedback on what to improve tomorrow!

---

**Welcome to complete life awareness! 🦚✨**
