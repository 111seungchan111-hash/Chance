import streamlit as st
from state import init_game_state, restart_game
from game_logic import handle_card_click

# ── 페이지 기본 설정 ──────────────────────────────────
st.set_page_config(page_title="기사 카드 기억력 게임", page_icon="⚔️", layout="wide")

# ── 프리미엄 CSS 테마 (다크 슬레이트 & 글래스모피즘) ──────────────────
st.markdown("""
<style>
/* 1. 전체 배경: 고급스러운 다크 블루/퍼플 그라데이션 */
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e1e2f 100%);
}

/* 2. 상단 기본 UI 요소 숨김 (앱 같은 느낌 강조) */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* 3. 제목 및 본문 텍스트: 선명하고 우아하게 */
h1 { 
    color: #f8fafc !important; 
    text-align: center;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    margin-bottom: 0.2rem;
}
p { 
    color: #cbd5e1 !important; 
    text-align: center;
    font-size: 1.1rem;
    font-weight: 500;
}
hr { border-color: rgba(255,255,255,0.1); }

/* 4. 카드 버튼 세팅 (글래스모피즘 & 3D 그림자) */
div.stButton > button {
    width: 100%;
    height: 160px;
    font-size: 72px;
    background: linear-gradient(145deg, #1e293b, #0f172a);
    color: #f8fafc;
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 16px;
    box-shadow: 6px 6px 15px rgba(0, 0, 0, 0.5), 
               -4px -4px 10px rgba(255, 255, 255, 0.03);
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}

/* 호버 시 떠오르는 듯한 글로우 효과 */
div.stButton > button:hover {
    transform: translateY(-5px) scale(1.03);
    border-color: rgba(255,255,255,0.3);
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.6), 
                0 0 15px rgba(100, 116, 139, 0.4);
    background: linear-gradient(145deg, #283548, #162032);
}

/* 클릭 액티브 상태 */
div.stButton > button:active {
    transform: translateY(2px) scale(0.98);
    box-shadow: inset 2px 2px 5px rgba(0,0,0,0.5);
}

/* 5. 맞춘 카드 (비활성화 상태) 커스텀 — 에메랄드 글로우 */
div.stButton > button[disabled] {
    background: linear-gradient(145deg, #064e3b, #022c22) !important;
    border: 1px solid #059669 !important;
    color: #34d399 !important;
    opacity: 0.9 !important;
    box-shadow: 0 0 15px rgba(5, 150, 105, 0.3) !important;
    transform: scale(0.95) !important;
    cursor: default !important;
}

/* 카드 내부 이모지 입체감 부여 */
div.stButton > button span {
    filter: drop-shadow(2px 4px 6px rgba(0,0,0,0.4));
}
</style>
""", unsafe_allow_html=True)

# ── 상태 초기화 ───────────────────────────────────────
init_game_state()

# ── 헤더 ─────────────────────────────────────────────
st.title("⚔️ 기사 카드 기억력 게임")
st.write("같은 기호의 카드를 찾아 짝을 맞춰보세요! 두 장을 선택하면 자동으로 비교합니다.")

# ── 대시보드 (진행률 및 시도 횟수) ───────────────────
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="🎯 시도 횟수 (Turns)", value=st.session_state.turns)
with col2:
    matches = len(st.session_state.matched_cards) // 2
    st.metric(label="🏆 맞춘 쌍 (Matches)", value=f"{matches} / 8")
with col3:
    st.write("") # Vertical alignment
    st.button("🔄 새 게임 시작", on_click=restart_game)

# 진행률 바 (진행 상태 시각화)
progress = len(st.session_state.matched_cards) / 16
st.progress(progress)
st.divider()

# ── 4×4 게임판 ────────────────────────────────────────
for row in range(4):
    cols = st.columns(4, gap="small")
    for col in range(4):
        idx = row * 4 + col
        with cols[col]:
            is_matched  = bool(idx in st.session_state.matched_cards)
            is_selected = bool(idx in st.session_state.selected_cards)
            is_open     = is_matched or is_selected

            # 앞면(이모지) vs 뒷면(물음표) 결정
            if is_open:
                label = st.session_state.cards[idx]
            else:
                label = "❓"

            st.button(
                label,
                key=f"card_{idx}",
                on_click=handle_card_click,
                args=(idx,),
                disabled=is_matched,  # 맞춘 카드는 버튼 비활성화
            )

# ── 게임 종료 메시지 및 황금 보물 떨어짐 애니메이션 ───
if st.session_state.game_over:
    st.success("🎉 퍼즐 완성! 엄청난 황금 보물을 획득하셨습니다!")
    
    import random
    treasure_html = """
    <style>
    @keyframes gold-fall {
        0% { transform: translateY(-10vh) rotate(0deg) scale(1.5); opacity: 1; }
        100% { transform: translateY(110vh) rotate(720deg) scale(1); opacity: 0; }
    }
    .treasure-drop {
        position: fixed;
        z-index: 999999;
        font-size: 3.5rem;
        pointer-events: none;
        animation: gold-fall linear forwards;
    }
    </style>
    """
    symbols = ['🪙', '💰', '💎', '🏆', '👑', '🥇', '💍']
    for i in range(80):
        symbol = random.choice(symbols)
        left = random.randint(0, 100)
        delay = random.uniform(0, 1.5)
        duration = random.uniform(2.5, 5.0)
        treasure_html += f'<div class="treasure-drop" style="left: {left}vw; top: -10%; animation-duration: {duration}s; animation-delay: {delay}s;">{symbol}</div>'

    st.markdown(treasure_html, unsafe_allow_html=True)

# ── 테스트 기록용 치트키 (맨 하단 위치) ───────────────
st.write("")
if st.button("🔑 테스트 전용: 게임 즉시 클리어 시연", use_container_width=True):
    st.session_state.matched_cards = set(range(16))
    st.session_state.game_over = True
    st.rerun()
