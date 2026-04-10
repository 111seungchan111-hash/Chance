import streamlit as st


def handle_card_click(idx):
    """카드를 클릭했을 때 실행되는 게임 로직입니다."""

    # 게임이 끝났으면 아무 작업도 하지 않음
    if st.session_state.game_over:
        return

    # 이미 맞춘 카드거나 현재 선택된 카드면 무시
    if idx in st.session_state.matched_cards or idx in st.session_state.selected_cards:
        return

    # 2장이 이미 열려 있었다면 둘 다 닫음 (다음 선택 시 자동으로 닫힘)
    if len(st.session_state.selected_cards) == 2:
        st.session_state.selected_cards = []

    # 카드를 선택된 목록에 추가
    st.session_state.selected_cards.append(idx)

    # 2장이 선택되었으면 같은지 비교
    if len(st.session_state.selected_cards) == 2:
        st.session_state.turns += 1
        idx1 = st.session_state.selected_cards[0]
        idx2 = st.session_state.selected_cards[1]

        if st.session_state.cards[idx1] == st.session_state.cards[idx2]:
            # 같으면: 맞춘 카드로 등록하고 선택 초기화
            st.session_state.matched_cards.add(idx1)
            st.session_state.matched_cards.add(idx2)
            st.session_state.selected_cards = []
            st.toast("짝을 찾았습니다! ✨", icon="✅")
        else:
            # 다르면: 다음 탭에서 자동으로 닫히기 전까지 표시
            st.toast("아닙니다! 기호를 잘 기억해두세요.", icon="❌")

    # 16장 모두 맞추면 게임 종료
    if len(st.session_state.matched_cards) == 16:
        st.session_state.game_over = True
