# Reworked from codebasics/project-genai-cold-email-generator (MIT, Copyright (c) 2024 codebasics).
# Same two step chain as the original: read a scraped page, then write a cold email.
# Changes: it reads a lead's own website instead of a careers page, writes as Daentra
# instead of AtliQ, uses a current Groq model, and every email is a draft. Nothing sends.
import os

from dotenv import load_dotenv
from langchain_core.exceptions import OutputParserException
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

load_dotenv()

RULES = """
Rules:
- Plain words, short sentences, under 130 words. No dashes of any kind. No exclamation points.
- If you have a first name, open with "Hi {{first_name}},". If not, open with
  "I was looking at {{org}}" and ask them to put you in contact with whoever runs treatments.
- Use only the facts given below. Do not invent numbers, names or customers.
- End with: "If this is worth a look, reach back out to me."
- Sign as the Daentra founder. No preamble, email body only, with a subject line first.
"""


class Chain:
    def __init__(self):
        self.llm = ChatGroq(
            temperature=0,
            groq_api_key=os.getenv("GROQ_API_KEY"),
            model_name=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
        )

    def extract_lead(self, cleaned_text):
        prompt = PromptTemplate.from_template(
            """
            ### SCRAPED TEXT FROM WEBSITE:
            {page_data}
            ### INSTRUCTION:
            The text is from the website of a business in horse racing or equine care.
            Return JSON with keys: `org`, `first_name` (a named owner or lead vet, or ""),
            `kind` (clinic, racetrack practice, stable, trainer, insurer or other),
            `services` (short list) and `location`.
            Only return valid JSON.
            ### VALID JSON (NO PREAMBLE):
            """
        )
        res = (prompt | self.llm).invoke({"page_data": cleaned_text[:12000]})
        try:
            return JsonOutputParser().parse(res.content)
        except OutputParserException:
            raise OutputParserException("Could not read the page. Fill the lead in by hand.")

    def write_mail(self, lead, offer):
        prompt = PromptTemplate.from_template(
            """
            ### LEAD:
            {lead}
            ### WHO THEY ARE TO US: {who}
            ### OFFER: {offer}
            ### WHY NOW (verified facts): {proof}
            ### THE ASK: {ask}
            ### INSTRUCTION:
            You write for Daentra. Daentra puts a camera and a small computer on the treatment
            light in a dental exam room. It watches the visit and writes the coded record, with
            nobody pressing anything. Daentra is bringing the same box to equine clinics where
            racehorses are treated. Write one cold email to this lead.
            """ + RULES + """
            ### EMAIL (NO PREAMBLE):
            """
        )
        res = (prompt | self.llm).invoke({
            "lead": str(lead), "who": offer["who"], "offer": offer["offer"],
            "proof": offer["proof"], "ask": offer["ask"],
        })
        return res.content
