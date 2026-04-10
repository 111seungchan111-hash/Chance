import streamlit as st
import random

# 카드 종류: 8가지 이모지 (각 2장씩, 총 16장)
EMOJIS = ["🏰", "⚔️", "🛡️", "🗡️", "👑", "🧲", "🪖", "🏹"]


def init_game_state():
    """앱 시작 시 게임 상태를 초기화합니다."""
    if "cards" not in st.session_state:
        deck = EMOJIS * 2
        random.shuffle(deck)
        st.session_state.cards = deck          # 카드 목록 (16장)

    if "selected_cards" not in st.session_state:
        st.session_state.selected_cards = []   # 현재 뒤집힌 카드 인덱스 (최대 2개)

    if "matched_cards" not in st.session_state:
        st.session_state.matched_cards = set() # 이미 맞춘 카드 인덱스

    if "game_over" not in st.session_state:
        st.session_state.game_over = False     # 게임 종료 여부
        
    if "turns" not in st.session_state:
        st.session_state.turns = 0             # 시도 횟수 카운터

def restart_game():
    """게임을 초기화하고 새로 시작합니다."""
    for key in ["cards", "selected_cards", "matched_cards", "game_over", "turns"]:
        if key in st.session_state:
            del st.session_state[key]
    init_game_state()
