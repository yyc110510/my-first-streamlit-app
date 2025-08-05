import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="학생 심리 상담 챗봇", page_icon="🧑‍🎓")
st.title("🧑‍🎓 학생 심리 상담 챗봇")
st.write("이 챗봇은 학생들의 심리 상담을 돕기 위해 만들어졌습니다. 고민이나 궁금한 점을 자유롭게 입력해 주세요.")

# OpenAI(Upstage) 클라이언트 설정
client = OpenAI(
    api_key=st.secrets["OPENAI_KEY"],
    base_url="https://api.upstage.ai/v1"
)

# 세션 상태에 메시지 저장
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "system", "content": "너는 친절한 심리 상담 선생님이야. 학생의 고민을 공감하고, 위로와 조언을 해줘."}
    ]

# 이전 대화 내용 출력
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.markdown(msg["content"])
    elif msg["role"] == "assistant":
        with st.chat_message("assistant"):
            st.markdown(msg["content"])

# 사용자 입력 받기
if prompt := st.chat_input("고민이나 궁금한 점을 입력해 주세요."):
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 스트리밍 응답 받기
    with st.chat_message("assistant"):
        response = ""
        stream = client.chat.completions.create(
            model="solar-pro2",
            messages=st.session_state["messages"],
            stream=True,
        )
        response_box = st.empty()
        for chunk in stream:
            if chunk.choices[0].delta.content is not None:
                response += chunk.choices[0].delta.content
                response_box.markdown(response + "▌")
        response_box.markdown(response)
        st.session_state["messages"].append({"role": "assistant", "content": response})
