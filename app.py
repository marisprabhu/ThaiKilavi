"""
🦚 Thaikilavi - Complete Life Companion Dashboard
5 Character Groups: Time, Goals, Emotions, Health, Wealth
"""
import streamlit as st
import requests
from datetime import datetime, date, timedelta
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import os

# Config
API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(
    page_title="Thaikilavi - Your Life Companion",
    page_icon="🦚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Beautiful styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 50%, #10b981 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
        font-weight: bold;
    }
    .tagline {
        text-align: center;
        color: #666;
        font-size: 1.2rem;
        margin-bottom: 2rem;
        font-style: italic;
    }
    .character-card {
        background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        border-left: 5px solid #3b82f6;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .score-card {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        color: white;
    }
    .metric-large {
        font-size: 2.5rem;
        font-weight: bold;
        margin: 0;
    }
    .metric-label {
        font-size: 0.9rem;
        opacity: 0.9;
    }
    .section-header {
        color: #1e3a8a;
        font-size: 1.8rem;
        font-weight: bold;
        margin: 2rem 0 1rem 0;
        border-bottom: 3px solid #3b82f6;
        padding-bottom: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Helper functions
def api_call(endpoint, method="GET", data=None, files=None):
    """API call helper"""
    url = f"{API_URL}{endpoint}"
    try:
        if method == "GET":
            response = requests.get(url, params=data)
        elif method == "POST":
            if files:
                response = requests.post(url, files=files, data=data)
            else:
                response = requests.post(url, json=data)
        elif method == "PATCH":
            response = requests.patch(url, json=data)
        
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"API Error: {str(e)}")
        return None

# Header
try:
    st.image("static/images/logo.png", width=150)
except:
    st.markdown("🦚", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">Thaikilavi</h1>', unsafe_allow_html=True)
st.markdown('<p class="tagline">"Your Complete Life Companion - Track, Analyze, Grow"</p>', unsafe_allow_html=True)

# Get user profile
profile = api_call("/api/profile")
if profile:
    user_name = profile.get('name', 'User')
    current_age = profile.get('current_age', 28)
    target_age = profile.get('target_age', 90)
    life_progress = ((current_age / target_age) * 100) if target_age > 0 else 0
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"**👤 {user_name}**")
    with col2:
        st.markdown(f"**🎂 Age: {current_age}**")
    with col3:
        st.progress(life_progress / 100, text=f"Life Progress: {life_progress:.0f}%")

st.divider()

# Sidebar
st.sidebar.title("🦚 Thaikilavi")
st.sidebar.markdown("*Your 5 Character Groups*")
page = st.sidebar.radio(
    "Navigate",
    ["🏠 Dashboard", "⏰ Time Management", "🎯 Life Goals", "😊 Emotions", 
     "💪 Health", "💰 Wealth", "🎤 Record Audio", "📝 Daily Feedback"]
)

# ===== DASHBOARD =====
if page == "🏠 Dashboard":
    st.markdown('<h2 class="section-header">Today\'s Overview</h2>', unsafe_allow_html=True)
    
    # Get today's feedback or scores
    today = date.today()
    feedback = api_call(f"/api/feedback/{today.isoformat()}")
    
    # 5 Character Scores
    col1, col2, col3, col4, col5 = st.columns(5)
    
    if feedback:
        scores = {
            'time': feedback.get('time_management_score', 5.0),
            'goals': feedback.get('goals_progress_score', 5.0),
            'emotions': feedback.get('emotional_wellness_score', 5.0),
            'health': feedback.get('health_score', 5.0),
            'wealth': feedback.get('wealth_score', 5.0)
        }
    else:
        scores = {'time': 5.0, 'goals': 5.0, 'emotions': 5.0, 'health': 5.0, 'wealth': 5.0}
    
    with col1:
        st.markdown(f"""
        <div class="score-card">
            <p class="metric-large">⏰</p>
            <p class="metric-large">{scores['time']:.1f}/10</p>
            <p class="metric-label">Time</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="score-card">
            <p class="metric-large">🎯</p>
            <p class="metric-large">{scores['goals']:.1f}/10</p>
            <p class="metric-label">Goals</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="score-card">
            <p class="metric-large">😊</p>
            <p class="metric-large">{scores['emotions']:.1f}/10</p>
            <p class="metric-label">Emotions</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="score-card">
            <p class="metric-large">💪</p>
            <p class="metric-large">{scores['health']:.1f}/10</p>
            <p class="metric-label">Health</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col5:
        st.markdown(f"""
        <div class="score-card">
            <p class="metric-large">💰</p>
            <p class="metric-large">{scores['wealth']:.1f}/10</p>
            <p class="metric-label">Wealth</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Quick Stats
    st.markdown('<h2 class="section-header">Quick Stats</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Time today
        time_data = api_call("/api/time/today")
        if time_data and time_data.get('entries'):
            total_time = sum(e.get('duration_minutes', 0) for e in time_data['entries'])
            st.metric("⏰ Time Tracked Today", f"{total_time} minutes")
        
        # Active goals
        goals_data = api_call("/api/goals")
        if goals_data and goals_data.get('goals'):
            active_count = len(goals_data['goals'])
            avg_progress = sum(g.get('progress', 0) for g in goals_data['goals']) / active_count if active_count > 0 else 0
            st.metric("🎯 Active Goals", f"{active_count} goals", f"{avg_progress:.0f}% avg progress")
    
    with col2:
        # Emotions today
        emotions_data = api_call("/api/emotions/recent", data={"days": 1})
        if emotions_data and emotions_data.get('entries'):
            latest_mood = emotions_data['entries'][0]
            st.metric("😊 Current Mood", latest_mood.get('mood', 'N/A').title(), 
                     f"{latest_mood.get('mood_score', 0)}/10")
        
        # Health today
        health_data = api_call("/api/health/recent", data={"days": 1})
        if health_data and health_data.get('entries'):
            latest_health = health_data['entries'][0]
            if latest_health.get('exercise_type'):
                st.metric("💪 Exercise Today", latest_health.get('exercise_type'), 
                         f"{latest_health.get('exercise_duration', 0)} min")
    
    # Quick Actions
    st.markdown('<h2 class="section-header">Quick Actions</h2>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🎤 Record Audio", use_container_width=True, type="primary"):
            st.switch_page("pages/record.py")
    
    with col2:
        if st.button("📝 Generate Daily Feedback", use_container_width=True):
            with st.spinner("Analyzing your day..."):
                result = api_call("/api/feedback/generate", method="POST")
                if result:
                    st.success("Feedback generated!")
                    st.rerun()
    
    with col3:
        if st.button("🎯 Add Life Goal", use_container_width=True):
            st.switch_page("pages/goals.py")

# ===== TIME MANAGEMENT =====
elif page == "⏰ Time Management":
    st.markdown('<h2 class="section-header">Time Management</h2>', unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["📊 View", "➕ Add Entry"])
    
    with tab1:
        time_data = api_call("/api/time/today")
        
        if time_data and time_data.get('entries'):
            entries = time_data['entries']
            
            # Summary
            total_time = sum(e.get('duration_minutes', 0) for e in entries)
            st.metric("Total Time Tracked Today", f"{total_time} minutes ({total_time/60:.1f} hours)")
            
            # Category breakdown
            categories = {}
            for e in entries:
                cat = e.get('category', 'other')
                categories[cat] = categories.get(cat, 0) + e.get('duration_minutes', 0)
            
            if categories:
                fig = px.pie(
                    values=list(categories.values()),
                    names=list(categories.keys()),
                    title='Time by Category',
                    hole=0.4
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Entries list
            st.markdown("### Today's Activities")
            for entry in entries:
                with st.expander(f"{entry.get('category', 'N/A').title()} - {entry.get('duration_minutes', 0)} min"):
                    st.write(f"**Activity:** {entry.get('activity', 'N/A')}")
                    st.write(f"**Productivity Score:** {entry.get('productivity_score', 0)}/10")
                    st.write(f"**Time:** {entry.get('timestamp', 'N/A')}")
        else:
            st.info("No time entries yet today. Add one below!")
    
    with tab2:
        with st.form("time_entry"):
            category = st.selectbox("Category", ["work", "digital", "family", "personal", "sleep", "commute", "other"])
            activity = st.text_input("Activity Description")
            duration = st.number_input("Duration (minutes)", min_value=1, value=30)
            productivity = st.slider("Productivity Score", 1, 10, 5)
            
            if st.form_submit_button("Add Time Entry", use_container_width=True):
                if activity:
                    data = {
                        "category": category,
                        "activity": activity,
                        "duration_minutes": duration,
                        "productivity_score": productivity
                    }
                    result = api_call("/api/time", method="POST", data=data)
                    if result:
                        st.success("Time entry added!")
                        st.rerun()

# ===== LIFE GOALS =====
elif page == "🎯 Life Goals":
    st.markdown('<h2 class="section-header">Life Long Goals</h2>', unsafe_allow_html=True)
    
    if profile:
        current_age = profile.get('current_age', 28)
        target_age = profile.get('target_age', 90)
        
        # Age Timeline
        st.markdown("### 🦚 Your Life Timeline")
        
        progress_pct = (current_age / target_age) * 100
        st.progress(progress_pct / 100, text=f"Age {current_age} of {target_age} ({progress_pct:.0f}%)")
        
        st.markdown(f"""
        <div style='text-align: center; padding: 1rem; background: #f0f9ff; border-radius: 10px; margin: 1rem 0;'>
            <p style='font-size: 1.2rem; margin: 0;'>
                🎂 <strong>Current Age: {current_age}</strong> | 
                🎯 <strong>Target Age: {target_age}</strong> | 
                ⏳ <strong>{target_age - current_age} years remaining</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Goals List
    goals_data = api_call("/api/goals")
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.markdown("### ➕ Add New Goal")
        with st.form("new_goal"):
            title = st.text_input("Goal Title")
            description = st.text_area("Why is this important?", height=80)
            category = st.selectbox("Category", ["career", "family", "health", "wealth", "personal"])
            target_age = st.number_input("Target Age", min_value=current_age, max_value=target_age, value=current_age+5)
            
            if st.form_submit_button("Add Goal", use_container_width=True):
                if title:
                    data = {
                        "title": title,
                        "description": description,
                        "category": category,
                        "target_age": target_age,
                        "created_at_age": current_age
                    }
                    result = api_call("/api/goals", method="POST", data=data)
                    if result:
                        st.success("Goal added!")
                        st.rerun()
    
    with col1:
        st.markdown("### Your Life Goals")
        
        if goals_data and goals_data.get('goals'):
            # Create visualization
            goals = goals_data['goals']
            
            fig = go.Figure()
            
            for goal in goals:
                fig.add_trace(go.Bar(
                    y=[goal['title']],
                    x=[goal['progress']],
                    orientation='h',
                    text=f"{goal['progress']:.0f}%",
                    textposition='auto',
                    name=f"Target: Age {goal['target_age']}"
                ))
            
            fig.update_layout(
                title='Goal Progress',
                xaxis_title='Progress (%)',
                xaxis=dict(range=[0, 100]),
                height=max(300, len(goals) * 60),
                showlegend=False
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Detailed list
            for goal in goals:
                with st.expander(f"{goal['title']} - {goal['progress']:.0f}% (Target: Age {goal['target_age']})"):
                    st.write(f"**Why:** {goal['description']}")
                    st.write(f"**Category:** {goal['category']}")
                    st.write(f"**Status:** {goal['status']}")
                    
                    years_left = goal['target_age'] - current_age
                    st.write(f"**Time Remaining:** {years_left} years")
                    
                    new_progress = st.slider("Update Progress", 0, 100, int(goal['progress']), key=f"goal_{goal['id']}")
                    
                    if st.button("Update", key=f"update_{goal['id']}"):
                        api_call(f"/api/goals/{goal['id']}", method="PATCH", data={"progress": new_progress})
                        st.success("Updated!")
                        st.rerun()
        else:
            st.info("No goals yet. Add your first life goal!")

# ===== EMOTIONS =====
elif page == "😊 Emotions":
    st.markdown('<h2 class="section-header">Emotional Wellness</h2>', unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["📊 View", "➕ Check In"])
    
    with tab1:
        emotions_data = api_call("/api/emotions/recent", data={"days": 7})
        
        if emotions_data and emotions_data.get('entries'):
            entries = emotions_data['entries']
            
            # Latest mood
            latest = entries[0]
            st.markdown(f"""
            <div class="character-card">
                <h3>Current Mood: {latest.get('mood', 'N/A').title()} ({latest.get('mood_score', 0)}/10)</h3>
                <p><strong>Energy:</strong> {latest.get('energy_level', 0)}/10</p>
                <p><strong>Stress:</strong> {latest.get('stress_level', 0)}/10</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Mood trend
            df = pd.DataFrame(entries)
            df['date'] = pd.to_datetime(df['date'])
            df = df.sort_values('date')
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=df['date'],
                y=df['mood_score'],
                mode='lines+markers',
                name='Mood Score',
                line=dict(color='#10b981', width=3)
            ))
            
            fig.update_layout(
                title='Mood Trend (Last 7 Days)',
                xaxis_title='Date',
                yaxis_title='Mood Score',
                yaxis=dict(range=[0, 10]),
                height=300
            )
            
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No emotional check-ins yet. Add one below!")
    
    with tab2:
        with st.form("emotion_entry"):
            st.markdown("### How are you feeling?")
            
            mood = st.selectbox("Mood", ["happy", "joyful", "excited", "peaceful", "content", 
                                         "neutral", "tired", "sad", "anxious", "stressed", "angry", "frustrated"])
            mood_score = st.slider("Mood Score", 1, 10, 5)
            
            col1, col2 = st.columns(2)
            with col1:
                energy = st.slider("Energy Level", 1, 10, 5)
            with col2:
                stress = st.slider("Stress Level", 1, 10, 5)
            
            triggers = st.text_area("What triggered this mood?", height=60)
            context = st.text_area("What's happening?", height=60)
            
            if st.form_submit_button("Save Mood Check-In", use_container_width=True):
                data = {
                    "mood": mood,
                    "mood_score": mood_score,
                    "energy_level": energy,
                    "stress_level": stress,
                    "triggers": triggers,
                    "context": context
                }
                result = api_call("/api/emotions", method="POST", data=data)
                if result:
                    st.success("Mood logged!")
                    st.rerun()

# ===== HEALTH =====
elif page == "💪 Health":
    st.markdown('<h2 class="section-header">Physical Wellness</h2>', unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["📊 View", "➕ Log Activity"])
    
    with tab1:
        health_data = api_call("/api/health/recent", data={"days": 7})
        
        if health_data and health_data.get('entries'):
            entries = health_data['entries']
            latest = entries[0]
            
            # Today's summary
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if latest.get('exercise_type'):
                    st.metric("Exercise", latest.get('exercise_type'), f"{latest.get('exercise_duration', 0)} min")
            
            with col2:
                if latest.get('sleep_hours'):
                    st.metric("Sleep", f"{latest.get('sleep_hours', 0):.1f} hours")
            
            with col3:
                if latest.get('steps'):
                    st.metric("Steps", f"{latest.get('steps', 0):,}")
            
            # Exercise log
            st.markdown("### Recent Activity")
            for entry in entries[:5]:
                if entry.get('exercise_type'):
                    st.write(f"**{entry.get('date')}:** {entry.get('exercise_type')} - {entry.get('exercise_duration')} min ({entry.get('exercise_intensity')})")
        else:
            st.info("No health entries yet. Log your first activity!")
    
    with tab2:
        with st.form("health_entry"):
            st.markdown("### Log Health Activity")
            
            exercise_type = st.text_input("Exercise Type (e.g., running, gym, yoga)")
            
            col1, col2 = st.columns(2)
            with col1:
                duration = st.number_input("Duration (minutes)", 0, 300, 30)
            with col2:
                intensity = st.selectbox("Intensity", ["low", "medium", "high"])
            
            col1, col2, col3 = st.columns(3)
            with col1:
                sleep = st.number_input("Sleep (hours)", 0.0, 24.0, 7.5, 0.5)
            with col2:
                water = st.number_input("Water (glasses)", 0, 20, 8)
            with col3:
                steps = st.number_input("Steps", 0, 50000, 0, 1000)
            
            energy = st.slider("Energy Level", 1, 10, 5)
            feeling = st.selectbox("Physical Feeling", ["great", "good", "okay", "tired", "sick", "sore"])
            
            if st.form_submit_button("Log Health Entry", use_container_width=True):
                data = {
                    "exercise_type": exercise_type,
                    "exercise_duration": duration,
                    "exercise_intensity": intensity,
                    "sleep_hours": sleep,
                    "water_glasses": water,
                    "steps": steps,
                    "energy_level": energy,
                    "physical_feeling": feeling
                }
                result = api_call("/api/health", method="POST", data=data)
                if result:
                    st.success("Health entry logged!")
                    st.rerun()

# ===== WEALTH =====
elif page == "💰 Wealth":
    st.markdown('<h2 class="section-header">Financial Wellness</h2>', unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["📊 View", "➕ Add Transaction"])
    
    with tab1:
        wealth_data = api_call("/api/wealth/recent", data={"days": 30})
        
        if wealth_data and wealth_data.get('entries'):
            entries = wealth_data['entries']
            
            # Calculate totals
            income = sum(e.get('amount', 0) for e in entries if e.get('transaction_type') == 'income')
            expenses = sum(e.get('amount', 0) for e in entries if e.get('transaction_type') == 'expense')
            net = income - expenses
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("💵 Income", f"${income:.2f}")
            with col2:
                st.metric("💸 Expenses", f"${expenses:.2f}")
            with col3:
                st.metric("💰 Net", f"${net:.2f}", delta=f"${net:.2f}")
            
            # Category breakdown
            categories = {}
            for e in entries:
                if e.get('transaction_type') == 'expense':
                    cat = e.get('category', 'other')
                    categories[cat] = categories.get(cat, 0) + e.get('amount', 0)
            
            if categories:
                fig = px.pie(
                    values=list(categories.values()),
                    names=list(categories.keys()),
                    title='Spending by Category',
                    hole=0.4
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Recent transactions
            st.markdown("### Recent Transactions")
            for entry in entries[:10]:
                trans_type = entry.get('transaction_type', 'N/A')
                icon = "💵" if trans_type == "income" else "💸"
                st.write(f"{icon} **{entry.get('category')}:** ${entry.get('amount', 0):.2f} - {entry.get('description', 'N/A')}")
        else:
            st.info("No financial entries yet. Track your first transaction!")
    
    with tab2:
        with st.form("wealth_entry"):
            trans_type = st.selectbox("Type", ["income", "expense", "investment", "savings"])
            
            col1, col2 = st.columns(2)
            with col1:
                category = st.selectbox("Category", 
                    ["salary", "food", "transport", "entertainment", "bills", "shopping", "health", "education", "other"])
            with col2:
                amount = st.number_input("Amount ($)", min_value=0.0, value=0.0, step=0.01)
            
            description = st.text_input("Description")
            
            col1, col2 = st.columns(2)
            with col1:
                necessity = st.selectbox("Classification", ["essential", "important", "optional", "luxury"])
            with col2:
                planned = st.checkbox("Was this planned?")
            
            if st.form_submit_button("Add Transaction", use_container_width=True):
                if amount > 0:
                    data = {
                        "transaction_type": trans_type,
                        "category": category,
                        "amount": amount,
                        "description": description,
                        "necessity": necessity,
                        "planned": planned
                    }
                    result = api_call("/api/wealth", method="POST", data=data)
                    if result:
                        st.success("Transaction recorded!")
                        st.rerun()

# ===== RECORD AUDIO =====
elif page == "🎤 Record Audio":
    st.markdown('<h2 class="section-header">Record Audio</h2>', unsafe_allow_html=True)
    
    st.info("🎤 Upload an audio file and Thaikilavi will analyze it across all 5 dimensions automatically!")
    
    audio_file = st.file_uploader("Choose audio file", type=['wav', 'mp3', 'm4a', 'flac'])
    
    if audio_file:
        st.audio(audio_file)
        
        if st.button("🔄 Transcribe & Analyze", use_container_width=True, type="primary"):
            with st.spinner("Transcribing and analyzing across all 5 dimensions..."):
                files = {"file": audio_file}
                result = api_call("/api/audio/upload", method="POST", files=files)
                
                if result:
                    st.success("✅ Audio analyzed!")
                    
                    st.markdown("### 📝 Transcription")
                    st.info(result.get('transcription', ''))
                    
                    st.markdown("### 🤖 AI Analysis")
                    analysis = result.get('analysis', {})
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("**⏰ Time Activities Detected:**")
                        time_activities = analysis.get('time_management', {}).get('activities', [])
                        for act in time_activities:
                            st.write(f"- {act.get('activity')}: {act.get('duration_minutes')} min")
                        
                        st.markdown("**😊 Emotions Detected:**")
                        emotions = analysis.get('emotions', {})
                        st.write(f"Mood: {emotions.get('primary_mood', 'N/A')} ({emotions.get('mood_score', 0)}/10)")
                        st.write(f"Energy: {emotions.get('energy_level', 0)}/10")
                        st.write(f"Stress: {emotions.get('stress_level', 0)}/10")
                    
                    with col2:
                        st.markdown("**💪 Health Activities:**")
                        health = analysis.get('health', {})
                        if health.get('exercise'):
                            ex = health['exercise']
                            st.write(f"- {ex.get('type')}: {ex.get('duration')} min")
                        if health.get('sleep_hours'):
                            st.write(f"- Sleep: {health.get('sleep_hours')} hours")
                        
                        st.markdown("**💰 Spending Detected:**")
                        spending = analysis.get('wealth', {}).get('spending', [])
                        for sp in spending:
                            st.write(f"- {sp.get('category')}: ${sp.get('amount')}")
                    
                    st.markdown("### ✨ Summary")
                    st.write(analysis.get('summary', ''))
                    
                    st.success("Entries created in all relevant dimensions!")
                    st.balloons()

# ===== DAILY FEEDBACK =====
elif page == "📝 Daily Feedback":
    st.markdown('<h2 class="section-header">Daily Comprehensive Feedback</h2>', unsafe_allow_html=True)
    
    today = date.today()
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        selected_date = st.date_input("Select Date", value=today)
        
        if st.button("Generate Feedback", use_container_width=True, type="primary"):
            with st.spinner("Analyzing your day across all 5 dimensions..."):
                result = api_call(f"/api/feedback/generate", method="POST", 
                                data={"target_date": selected_date.isoformat()})
                
                if result:
                    st.success("Feedback generated!")
                    st.rerun()
    
    with col1:
        try:
            feedback = api_call(f"/api/feedback/{selected_date.isoformat()}")
            
            if feedback:
                # Overall score
                overall = feedback.get('overall_score', 0)
                st.markdown(f"""
                <div style='text-align: center; padding: 2rem; background: linear-gradient(135deg, #10b981 0%, #059669 100%); 
                           border-radius: 15px; color: white; margin-bottom: 2rem;'>
                    <h2>Overall Life Score</h2>
                    <p style='font-size: 3rem; margin: 0; font-weight: bold;'>{overall:.1f}/10</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Individual scores
                st.markdown("### 5 Character Scores")
                
                col1, col2, col3, col4, col5 = st.columns(5)
                
                with col1:
                    st.metric("⏰ Time", f"{feedback.get('time_management_score', 0):.1f}/10")
                with col2:
                    st.metric("🎯 Goals", f"{feedback.get('goals_progress_score', 0):.1f}/10")
                with col3:
                    st.metric("😊 Emotions", f"{feedback.get('emotional_wellness_score', 0):.1f}/10")
                with col4:
                    st.metric("💪 Health", f"{feedback.get('health_score', 0):.1f}/10")
                with col5:
                    st.metric("💰 Wealth", f"{feedback.get('wealth_score', 0):.1f}/10")
                
                # Detailed feedback
                st.markdown("### Detailed Feedback")
                
                with st.expander("⏰ Time Management", expanded=True):
                    st.write(feedback.get('time_feedback', 'No feedback'))
                
                with st.expander("🎯 Goals Progress"):
                    st.write(feedback.get('goals_feedback', 'No feedback'))
                
                with st.expander("😊 Emotional Wellness"):
                    st.write(feedback.get('emotions_feedback', 'No feedback'))
                
                with st.expander("💪 Health"):
                    st.write(feedback.get('health_feedback', 'No feedback'))
                
                with st.expander("💰 Wealth"):
                    st.write(feedback.get('wealth_feedback', 'No feedback'))
                
                # Action items
                st.markdown("### 🎯 Action Items")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**What to Change:**")
                    changes = feedback.get('what_to_change', '').split('\n')
                    for change in changes:
                        if change.strip():
                            st.write(f"- {change}")
                    
                    st.markdown("**What to Improve:**")
                    improvements = feedback.get('what_to_improve', '').split('\n')
                    for imp in improvements:
                        if imp.strip():
                            st.write(f"- {imp}")
                
                with col2:
                    st.markdown("**Priorities Tomorrow:**")
                    priorities = feedback.get('priorities_tomorrow', '').split('\n')
                    for priority in priorities:
                        if priority.strip():
                            st.write(f"- {priority}")
            
        except:
            st.info("No feedback for this date. Generate one using the button!")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("**🦚 Thaikilavi v1.0**")
st.sidebar.markdown("*Your Complete Life Companion*")

# Health check
try:
    health = api_call("/api/health")
    if health and health.get('status') == 'healthy':
        st.sidebar.success("✅ Connected to API")
    else:
        st.sidebar.error("❌ API issue")
except:
    st.sidebar.error("❌ Backend not running")
