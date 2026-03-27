# from dotenv import load_dotenv
# load_dotenv()
import streamlit as st
from langchain_openai import ChatOpenAI


chat_model = ChatOpenAI()

st.title("인공지능 시인")

content = st.text_input("시의 주제를 제시해주세요.")

if st.button("시 작성 요청하기"):
    with st.spinner('wait for it...'):
        result = chat_model.invoke(content + "에 대한 시를써줘").content
        st.write(result)


# from langchain_openai import OpenAI
# llm = OpenAI()
# result = llm.invoke("내가 좋아하는 동물은?")
# print(result)

# result = chat_model.invoke(content + "에 대한 시를 써줘").content
# print(result)

# st.title('This is a title')
# st.title('_Streamlit_ is :blue[cool] :sunglasses')

# st.write("시의 주제는", title)