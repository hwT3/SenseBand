"""
SenseBand - نموذج أولي يعمل 100%
أسوارة ذكية لمساعدة الأشخاص الصم
"""

import streamlit as st
import time

# إعداد الصفحة
st.set_page_config(
    page_title="SenseBand",
    page_icon="⌚",
    layout="wide"
)

# CSS
st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); }
    
    .watch-frame {
        width: 300px;
        height: 300px;
        background: linear-gradient(145deg, #2d2d44, #1a1a2e);
        border-radius: 50%;
        margin: 20px auto;
        display: flex;
        justify-content: center;
        align-items: center;
        box-shadow: 0 0 50px rgba(255, 115, 0, 0.4);
        border: 6px solid #FF7300;
    }
    
    .watch-screen {
        width: 250px;
        height: 250px;
        background: #000;
        border-radius: 50%;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        padding: 20px;
    }
    
    .watch-icon { font-size: 50px; }
    .watch-text { color: white; font-size: 18px; direction: rtl; margin: 10px 0; word-wrap: break-word; }
    .watch-label { color: #FF7300; font-size: 14px; font-weight: bold; }
    .watch-time { color: #888; font-size: 12px; margin-bottom: 10px; }
    
    .danger-mode .watch-screen { background: linear-gradient(145deg, #ff4444, #cc0000) !important; }
    
    .title { text-align: center; color: #FF7300; font-size: 2.5rem; font-weight: bold; margin: 20px 0; }
    .subtitle { text-align: center; color: #aaa; font-size: 1rem; margin-bottom: 20px; }
    
    .text-display {
        font-size: 22px;
        color: white;
        text-align: center;
        direction: rtl;
        padding: 20px;
        background: rgba(0,0,0,0.5);
        border-radius: 15px;
        border: 2px solid #FF7300;
        margin: 10px 0;
        min-height: 60px;
    }
    
    .vibration-indicator {
        display: flex;
        justify-content: center;
        gap: 8px;
        margin: 15px 0;
    }
    .vib-dot {
        width: 15px;
        height: 15px;
        background: #FF7300;
        border-radius: 50%;
    }
    .vib-dot.off { background: #333; }
</style>
""", unsafe_allow_html=True)

# Initialize state
if 'text' not in st.session_state:
    st.session_state.text = "مرحباً! 👋"
if 'icon' not in st.session_state:
    st.session_state.icon = "👋"
if 'label' not in st.session_state:
    st.session_state.label = "جاهز"
if 'danger' not in st.session_state:
    st.session_state.danger = False
if 'vib' not in st.session_state:
    st.session_state.vib = 1

def check_danger(text):
    danger_words = ["خطر", "انتبه", "حريق", "مساعدة", "طوارئ", "نجدة", "اهرب"]
    return any(w in text for w in danger_words)

def update_display(text, icon, label):
    st.session_state.text = text
    st.session_state.icon = icon
    st.session_state.label = label
    st.session_state.danger = check_danger(text)
    st.session_state.vib = 6 if st.session_state.danger else 2

# Header
st.markdown('<h1 class="title">⌚ SenseBand</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">تحويل الكلام إلى نص على الساعة</p>', unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 💬 أدخل النص")
    
    # Text input
    user_text = st.text_input("اكتب ما تريد عرضه:", placeholder="اكتب هنا...")
    
    if st.button("📤 عرض على الساعة", use_container_width=True, type="primary"):
        if user_text:
            icon = "⚠️" if check_danger(user_text) else "💬"
            label = "تحذير!" if check_danger(user_text) else "رسالة"
            update_display(user_text, icon, label)
            st.rerun()
    
    st.markdown("---")
    st.markdown("### 💡 أمثلة سريعة")
    
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("👋 السلام عليكم", use_container_width=True):
            update_display("السلام عليكم", "👋", "تحية")
            st.rerun()
    with c2:
        if st.button("😊 كيف حالك؟", use_container_width=True):
            update_display("كيف حالك؟", "😊", "سؤال")
            st.rerun()
    with c3:
        if st.button("🙏 شكراً", use_container_width=True):
            update_display("شكراً جزيلاً", "🙏", "شكر")
            st.rerun()
    
    c4, c5, c6 = st.columns(3)
    with c4:
        if st.button("⚠️ انتبه!", use_container_width=True):
            update_display("انتبه! خطر!", "⚠️", "تحذير!")
            st.rerun()
    with c5:
        if st.button("🆘 مساعدة!", use_container_width=True):
            update_display("أحتاج مساعدة!", "🆘", "طوارئ!")
            st.rerun()
    with c6:
        if st.button("🔄 مسح", use_container_width=True):
            update_display("مرحباً! 👋", "👋", "جاهز")
            st.session_state.danger = False
            st.session_state.vib = 1
            st.rerun()

with col2:
    st.markdown("### ⌚ شاشة الساعة")
    
    # Watch display
    danger_class = "danger-mode" if st.session_state.danger else ""
    current_time = time.strftime("%H:%M")
    
    st.markdown(f"""
    <div class="watch-frame {danger_class}">
        <div class="watch-screen">
            <span class="watch-time">{current_time}</span>
            <span class="watch-icon">{st.session_state.icon}</span>
            <p class="watch-text">{st.session_state.text}</p>
            <span class="watch-label">{st.session_state.label}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Vibration indicator
    dots = ''.join([f'<span class="vib-dot{"" if i < st.session_state.vib else " off"}"></span>' for i in range(6)])
    vib_text = "📳📳📳 اهتزاز قوي!" if st.session_state.vib >= 5 else "📳 اهتزاز خفيف"
    
    st.markdown(f"""
    <div class="vibration-indicator">{dots}</div>
    <p style="text-align: center; color: #aaa;">{vib_text}</p>
    """, unsafe_allow_html=True)
    
    # Text display
    st.markdown("### 📝 النص المعروض")
    st.markdown(f'<div class="text-display">{st.session_state.text}</div>', unsafe_allow_html=True)

st.markdown('<p style="text-align: center; color: #666; padding: 30px;">🎓 SenseBand - هاكاثون طويق 2025</p>', unsafe_allow_html=True)
