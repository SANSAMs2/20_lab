import streamlit as st
from openai import OpenAI
import base64 # 실습 5를 위해 미리 추가

# --- 앱 제목 및 설정 ---
st.title("챗봇 & 이미지 생성기 (GPT-5-mini & GPT-Image-1-mini)")

# --- 1. OpenAI API Key 입력 ---
# API Key를 웹 페이지에서 입력 받도록 합니다 (type="password" 사용) 
api_key = st.text_input(
    "OpenAI API Key를 입력하세요:",
    type="password"
)
# client 객체 초기화 (Key가 입력되었을 때만)
client = None
if api_key:
    client = OpenAI(api_key=api_key)
    st.success("API Key가 설정되었습니다. 이제 질문을 입력하세요!")
else:
    st.warning("계속하려면 OpenAI API Key를 입력해주세요.")
    # Key가 없으면 이후 기능을 실행하지 않도록 합니다.
    st.stop()
    
# --- 2. 챗봇 기능 (사용자 질문 입력 및 응답 출력) ---

# 사용자의 질문을 입력받는 텍스트 영역
user_prompt = st.text_area("GPT-5-mini에게 질문을 입력하세요:")

# 질문 전송 버튼
if st.button("질문하기"):
    if user_prompt:
        try:
            with st.spinner("응답 생성 중..."):
                # 챗봇 모델 호출 (모델명은 과제에 맞춰 gpt-5-mini로 가정)
                # **참고**: 실제 OpenAI API에서는 gpt-5-mini가 없을 수 있습니다.
                # 과제 요구사항에 맞춰 코드를 작성합니다.
                response = client.chat.completions.create(
                    model="gpt-5-mini", # 과제 요구사항 모델 
                    messages=[
                        {"role": "user", "content": user_prompt}
                    ]
                )
                
                # 응답 출력
                st.subheader("GPT-5-mini의 응답:")
                st.write(response.choices[0].message.content)
                
        except Exception as e:
            st.error(f"오류가 발생했습니다: {e}")
            st.error("API Key나 모델 이름(gpt-5-mini)을 확인해주세요.")
    else:
        st.error("질문을 입력해주세요.")

# --- 실습 5. 이미지 생성 기능 ---
st.header("🎨 이미지 생성기 (GPT-Image-1-mini)")

# 사용자가 이미지 프롬프트를 입력할 텍스트 입력 위젯
image_prompt = st.text_input("생성하고 싶은 이미지 프롬프트를 입력하세요:")

# 이미지 생성 버튼
if st.button("이미지 생성하기"):
    if image_prompt and client:
        try:
            with st.spinner("이미지 생성 중... 잠시만 기다려주세요."):
                
                # 1. 이미지 생성 API 호출
                # model="gpt-image-1-mini"와 b64_json 사용이 요구사항입니다.
                img_response = client.images.generate(
                    model="gpt-image-1-mini", # 과제 요구사항 모델
                    prompt=image_prompt,
                    response_format="b64_json", # b64_json 형식으로 응답 요청
                    n=1 # 이미지 1개 생성
                )
                
                # 2. b64_json 데이터 추출 및 디코딩
                # 응답 데이터에서 base64 인코딩된 문자열을 가져옵니다.
                b64_image_data = img_response.data[0].b64_json
                
                # base64 문자열을 실제 이미지 바이트로 디코딩합니다.
                # (실습 자료에 제공된 코드 예시 활용)
                image_bytes = base64.b64decode(b64_image_data)
                
                # 3. 이미지 출력
                st.success("이미지 생성 완료!")
                # 메모리 상의 이미지 바이트를 Streamlit에 보여줍니다.
                st.image(image_bytes, caption=image_prompt)
                
        except Exception as e:
            st.error(f"이미지 생성 중 오류가 발생했습니다: {e}")
            st.error("API Key와 프롬프트 내용을 확인해주세요.")
    elif not image_prompt:
        st.error("이미지 생성을 위한 프롬프트를 입력해주세요.")
    else:
        st.error("먼저 OpenAI API Key를 입력해야 합니다.")