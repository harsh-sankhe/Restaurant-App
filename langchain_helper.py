import os
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_groq import ChatGroq

# 1. Load key from local .env file (when running in VS Code)
load_dotenv()

# 2. Safely check Streamlit Cloud Secrets without crashing locally
try:
    if "GROQ_API_KEY" in st.secrets:
        os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.7)
parser = StrOutputParser()

def generate_restaurant_name_and_items(cuisine: str):
    prompt_template_name = PromptTemplate(
        input_variables=["cuisine"],
        template=(
            "I want to open a restaurant for {cuisine} food. "
            "Suggest one catchy, fancy name for it. Only return the name, nothing else."
        ),
    )
    name_chain = prompt_template_name | llm | parser

    prompt_template_items = PromptTemplate(
        input_variables=["restaurant_name", "cuisine"],
        template=(
            "Suggest 8 signature {cuisine} menu items for a restaurant named {restaurant_name}. "
            "Include a fitting food emoji before each dish name and a short 5-word description. "
            "Return them as a comma-separated list."
        ),
    )
    food_items_chain = prompt_template_items | llm | parser

    chain = (
        RunnablePassthrough.assign(restaurant_name=name_chain)
        | RunnablePassthrough.assign(menu_items=food_items_chain)
    )

    return chain.invoke({"cuisine": cuisine})
