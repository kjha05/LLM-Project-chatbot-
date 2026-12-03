from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

Prompt = ChatPromptTemplate.from_messages(
[
    ("system",'you are a helpful assistant, please respond to the question asked'),
     ("user", "Question:{question}")
]
)

#stream framework
st.title("This is my first chatbot using ollama and Gemma2:2g")
input_text = st.text_input("Ask question to my GPT")

#Ollama model integration
llm = Ollama(model="gemma2:2b")
output_parser = StrOutputParser()
chain = Prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({'question':input_text}))
