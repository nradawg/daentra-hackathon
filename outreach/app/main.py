# Reworked from codebasics/project-genai-cold-email-generator (MIT, Copyright (c) 2024 codebasics).
# Same Streamlit flow: paste a URL, read the page, write the email. Now the URL is a lead's own
# website and you pick which kind of buyer they are. Shows a draft. It never sends.
import streamlit as st
from langchain_community.document_loaders import WebBaseLoader

from chains import Chain
from offers import Offers
from utils import clean_text


def create_streamlit_app(llm, offers, clean_text):
    st.title("Daentra outreach drafts")
    url_input = st.text_input("Lead's website:", value="")
    segment = st.selectbox("Who they are:", offers.segments())
    if st.button("Draft"):
        try:
            data = clean_text(WebBaseLoader([url_input]).load().pop().page_content)
            lead = llm.extract_lead(data)
            st.json(lead)
            st.code(llm.write_mail(lead, offers.pick(segment)), language="markdown")
            st.caption("Draft only. Read it, fix it, and send it yourself.")
        except Exception as e:
            st.error(f"An Error Occurred: {e}")


if __name__ == "__main__":
    st.set_page_config(layout="wide", page_title="Daentra outreach drafts")
    create_streamlit_app(Chain(), Offers(), clean_text)
