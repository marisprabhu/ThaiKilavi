# 🦚 Thaikilavi - Your Complete Life Companion

> *"Thaikilavi" - The Dancing Peacock of Life Wisdom*

A comprehensive AI-powered life companion that tracks and analyzes your life across 5 key dimensions through voice and provides intelligent feedback.

## 🌟 The 5 Character Groups

### 1. ⏰ Time Management
- Track how you spend your time (digital, work, family, personal)
- Productivity analysis with graphs
- Hourly breakdown and weekly trends
- AI-powered time optimization suggestions

### 2. 🎯 Life Long Goals  
- Set goals with age-based timeline
- See where you are vs where you want to be
- Age progression visualization (Current: 28 → Target: 40 → Lifetime: 90)
- Milestone tracking and progress monitoring

### 3. 😊 Emotions
- Daily mood tracking (happy, sad, anxious, peaceful, etc.)
- Mood score (1-10) with trend graphs
- Energy and stress level monitoring
- Emotional trigger identification

### 4. 💪 Health
- Physical activity tracking
- Sleep quality and duration
- Exercise log with intensity levels
- Steps, water intake, energy levels

### 5. 💰 Wealth
- Income and expense tracking
- Spending categorization
- Essential vs optional spending analysis
- Monthly savings goals

## 🎤 Audio Analysis Magic

**Simply record your thoughts, and Thaikilavi automatically:**

```
You say: "Had a stressful day at work, spent 8 hours coding,
          skipped gym, bought expensive lunch for $50"

Thaikilavi analyzes and creates:
⏰ Time Entry: Work - Coding - 8 hours
😊 Emotion: Stressed (4/10), Energy: Low
💪 Health: No exercise today (missed gym)
💰 Wealth: Expense - Food - $50 (unplanned)
```

**Then provides comprehensive feedback:**
```
Daily Analysis:
- Time: High work hours affecting work-life balance
- Emotions: Stress from deadlines detected
- Health: 3 days without exercise - priority tomorrow!
- Wealth: Unplanned spending up this week
- Overall Score: 6.5/10

What to Change Tomorrow:
1. Set hard stop at 6pm for work
2. Morning gym session (non-negotiable)
3. Prepare lunch to save $50/week
```

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- 4GB+ RAM
- Internet connection
- NVIDIA API key (FREE from https://build.nvidia.com/)

### Installation

```bash
# 1. Extract and navigate
cd thaikilavi

# 2. Create virtual environment
python -m venv venv

# Windows activation:
venv\Scripts\activate

# Mac/Linux activation:
source venv/bin/activate

# 3. Install PyTorch first (for Whisper)
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu

# 4. Install other dependencies
pip install -r requirements.txt

# 5. Configure environment
copy .env.example .env
notepad .env
# Add your NVIDIA_API_KEY and personal info

# 6. Initialize database
python scripts/init_db.py

# 7. Start backend (Terminal 1)
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

# 8. Start frontend (Terminal 2)
streamlit run app.py
```

**Access:** http://localhost:8501

## 📊 Dashboard Overview

```
┌──────────────────────────────────────────────────────────────────┐
│  🦚 THAIKILAVI                  Your Life Companion               │
│                                                                   │
│  [Your Name], Age 28                    Life Progress ████░░ 31%  │
│  Target Age: 90                         Years Remaining: 62       │
└───────────────────────────────────────────────────────────────────┘

┌──────────── 5 CHARACTER OVERVIEW ─────────────────────────────────┐
│                                                                   │
│  ⏰ TIME 7.5/10  │ 🎯 GOALS 6/10  │ 😊 MOOD 8/10  │ 💪 HEALTH 7/10 │
│  Work: 8h        │ 5 Active       │ Happy         │ Exercised 30m  │
│  Digital: 2h     │ 3 On Track     │ Low Stress    │ Sleep: 7.5h    │
│                  │                │               │                │
│  💰 WEALTH 6.5/10                                                 │
│  Today: +$115 | Month: Saved $1,200/$1,500 (80%)                 │
│                                                                   │
└───────────────────────────────────────────────────────────────────┘

[Detailed Views] ⏰  🎯  😊  💪  💰  📝 Daily Feedback
```

## 🎯 Life Goals Age Timeline Example

```
YOUR LIFE JOURNEY

  Birth ────┬──────────────┬───────────┬──────────┬──── Target
    0       │      28      │    40     │    65    │    90
            │  (YOU ARE    │           │          │
            │   HERE!)     │           │          │
            ▼              ▼           ▼          ▼
        Start Career   Peak Goals   Retirement  Legacy
        
Active Goals:
┌─────────────────────────────────────────────────────────────┐
│ Age 30: Master AI & ML           [75% ████████░]            │
│   Years left: 2 | Status: Excellent pace!                   │
│                                                              │
│ Age 35: Buy First House          [40% ████░░░░]            │
│   Years left: 7 | Status: Need to accelerate savings       │
│                                                              │
│ Age 40: Start Own Business       [30% ███░░░░░]            │
│   Years left: 12 | Status: On track, keep learning         │
│                                                              │
│ Age 65: Retire with $2M          [10% █░░░░░░░]            │
│   Years left: 37 | Status: Start investing more            │
└─────────────────────────────────────────────────────────────┘
```

## 🎤 Using Audio (Core Feature)

### Method 1: Upload Audio File

1. Record voice note on phone (WhatsApp, Voice Memos, etc.)
2. Transfer to computer
3. Go to "🎤 Record Audio" tab
4. Upload file (.wav, .mp3, .m4a)
5. Thaikilavi transcribes + analyzes automatically!

### Method 2: Browser Recording (Coming Soon)

Direct recording in the web interface.

### What to Say in Your Audio

**Be natural! Just talk about your day:**

```
Example 1 (Morning):
"Good morning Thaikilavi, slept 7 hours last night, feeling 
energized. Planning to work on the AI project for 4 hours today, 
then gym for an hour. My goal is to launch the project by age 30."

Example 2 (Evening):
"Hey, so today was tough. Spent 9 hours at work, way too long. 
Feeling stressed and tired. Skipped the gym again, that's 3 days now. 
Ordered takeout for $40, should have cooked. Tomorrow I need to do 
better."

Example 3 (Reflective):
"Been thinking about my goals. I'm 28 now, want to buy a house by 35. 
That's 7 years. Currently saved $10,000, need $60,000 for down payment. 
That means I need to save $7,000 per year. Doable if I cut entertainment 
spending."
```

**Thaikilavi extracts ALL relevant info automatically!**

## 📝 Daily Feedback Example

```
═══════════════════════════════════════════════════════════════
THAIKILAVI DAILY FEEDBACK
Friday, February 14, 2026

OVERALL LIFE SCORE: 7.4/10 🌟
═══════════════════════════════════════════════════════════════

⏰ TIME MANAGEMENT: 7.5/10
✓ Good productivity (8 hours focused work)
✓ Balanced distribution across activities
⚠ Digital time increasing (2h → 3h trend)
💡 Tomorrow: Block 2-hour deep work slot

🎯 LIFE GOALS: 6.0/10
✓ "Master AI" goal: 75% complete, excellent pace!
⚠ "Buy House" goal: Only 40% at age 28, need acceleration
⚠ No progress on business goal this week
💡 Tomorrow: 1 hour on business plan research

😊 EMOTIONAL WELLNESS: 8.0/10
✓ Happy mood most of day (8/10)
✓ Low stress levels (3/10)
✓ High energy (8/10)
Pattern: Exercise correlates with better mood

💪 HEALTH: 7.0/10
✓ Exercised 30 minutes (running)
✓ Good sleep (7.5 hours)
⚠ Water intake: 6 glasses (target: 8)
⚠ No strength training this week
💡 Tomorrow: Add 20min strength exercises

💰 WEALTH: 6.5/10
✓ Positive cash flow today (+$115)
⚠ Entertainment spending up 25% this month
⚠ $50 unplanned lunch (could save $250/month)
💡 Tomorrow: Prepare lunch, save $50

═══════════════════════════════════════════════════════════════
WHAT TO CHANGE TOMORROW:
═══════════════════════════════════════════════════════════════
1. ⏰ Reduce digital time: 3h → 2h
2. 💪 Drink 8 glasses of water
3. 💰 Bring lunch (save $15)
4. 🎯 Spend 1h on business plan

═══════════════════════════════════════════════════════════════
PRIORITIES FOR SUCCESS:
═══════════════════════════════════════════════════════════════
1. 🎯 Keep AI learning momentum (almost there!)
2. 💰 Increase savings by $200/month for house goal
3. 💪 Maintain exercise 5x/week minimum

═══════════════════════════════════════════════════════════════
```

## 🏗️ File Structure

```
thaikilavi/
├── backend/
│   ├── main.py                 # FastAPI with all endpoints
│   ├── models.py               # 5 character databases
│   ├── ai_service.py           # Comprehensive AI analysis
│   ├── transcription.py        # Whisper integration
│   ├── database.py             # SQLite setup
│   └── banner.py               # Startup banner
│
├── static/images/
│   ├── logo.svg                # Dancing peacock (vector)
│   └── logo.png                # Dancing peacock (raster)
│
├── scripts/
│   └── init_db.py              # Database initialization
│
├── app.py                      # Complete dashboard
├── requirements.txt            # All dependencies
├── .env.example               # Configuration template
└── README.md                  # This file
```

## 💡 Key Features

### Automatic from Single Audio
- ✅ Extracts time spent on activities
- ✅ Identifies emotions and stress levels
- ✅ Detects health activities mentioned
- ✅ Captures spending amounts
- ✅ Links to your age-based life goals
- ✅ Generates comprehensive feedback

### Manual Entry Available
- Can manually add entries for any dimension
- Quick entry forms
- Bulk import from CSV

### Smart Cross-Dimensional Analysis
- "Low sleep → low productivity" detection
- "Exercise → better mood" correlation
- "Overspending → financial stress" patterns
- Age-adjusted recommendations

## 🎨 Dashboard Features

### Time Management View
- Pie chart: Time by category
- Line graph: Productivity over week
- Heatmap: Hourly activity patterns
- Recommendations: Time optimization

### Life Goals View
- Age timeline visualization
- Progress bars for each goal
- Years remaining calculator
- Milestone tracking

### Emotions View
- Mood trend graph (7-30 days)
- Trigger identification
- Energy/stress correlation
- Pattern analysis

### Health View
- Exercise log calendar
- Sleep quality chart
- Weekly fitness summary
- Goal vs actual comparison

### Wealth View
- Income vs expenses graph
- Spending category breakdown
- Savings progress bar
- Monthly trends

## 💰 Cost

**With NVIDIA Nemotron: $0/month**
- Free Nemotron API
- Local Whisper (free)
- Local database (free)

**With Claude (Optional): ~$5-15/month**
- Better emotional intelligence
- More nuanced feedback

## 🔐 Privacy

- ✅ All data stored locally on your computer
- ✅ Only audio transcription sent to AI (not the audio itself)
- ✅ Minimal context sent for analysis
- ✅ No tracking or data selling
- ✅ You own 100% of your data

## 🚧 Roadmap

### Current (v1.0)
- ✅ All 5 character tracking
- ✅ Audio analysis
- ✅ Daily feedback
- ✅ Basic visualizations

### Coming Soon (v1.1)
- [ ] Browser audio recording
- [ ] Mobile app
- [ ] Weekly/monthly reports
- [ ] Goal achievement celebrations
- [ ] Export to PDF

### Future (v2.0)
- [ ] Calendar integration
- [ ] Habit tracking
- [ ] Social sharing (optional)
- [ ] AI coaching conversations

## 🎯 Best Practices

### For Best Results

**Daily Routine:**
1. Morning: Record quick voice note about plans
2. Evening: 2-minute audio summarizing your day
3. Review Thaikilavi's feedback
4. Adjust tomorrow's priorities

**Weekly Review:**
1. Check all 5 character scores
2. Review goal progress vs age timeline
3. Identify patterns
4. Plan next week

**Be Honest:**
- Thaikilavi doesn't judge
- Honest input = better insights
- Track good AND bad days

## 🔧 Troubleshooting

### Backend won't start
```bash
# Make sure you're in project root
cd thaikilavi

# Activate venv
venv\Scripts\activate

# Run from root
python -m uvicorn backend.main:app --reload
```

### Audio upload fails
- Check file format (.wav, .mp3, .m4a supported)
- File size < 100MB
- Make sure backend is running

### Database errors
```bash
# Reinitialize database
python scripts/init_db.py
# Choose option 1
```

## 📞 Support

### Common Issues
1. "Module not found" → Activate venv
2. "Port in use" → Kill process or use different port
3. "API key invalid" → Check .env file

### Getting Help
- Review error messages in terminal
- Check backend logs
- Verify API key from https://build.nvidia.com/

## 🙏 Philosophy

**Thaikilavi** (Thai-kil-avi) represents the dancing peacock - beautiful, graceful, and aware. Like the peacock displays its magnificent feathers, Thaikilavi helps you see the full spectrum of your life across all dimensions.

The 5 character groups represent the complete picture of human life:
- ⏰ **Time**: How you spend your limited days
- 🎯 **Goals**: Where you're heading in life
- 😊 **Emotions**: How you feel along the journey
- 💪 **Health**: Your physical vessel
- 💰 **Wealth**: Your material security

By tracking and analyzing all five together, you get true wisdom about your life.

---

**Start your journey with Thaikilavi today!** 🦚✨

Built with care for complete life awareness and growth.
