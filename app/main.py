import os
from langchain.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv

class MusicLLM:
    def __init__(self,temperature=0.7):
        self.llm=ChatGroq(
            temperature=temperature,
            groq_api_key=os.getenv("GROQ_API_KEY"),
            model_name="llama3-8b-8192"

        )
    #This function will generate a melody based on the user input.melody is basically a list of notes.
    def generate_melody(self,user_input):
        prompt=ChatPromptTemplate.from_template(
            f"Generate a melody based on this input: {input}. Represent it as a space separated notes (eg., C4 D4 E4) "

        )
        chain=prompt | self.llm
        return chain.invoke({"input":user_input}).content.strip()

    #This function will generate a harmony based on the melody. Harmony is basically a list of chords.
    def generate_harmony(self,melody):
        prompt=ChatPromptTemplate.from_template(
            "Create harmony chords for this melody: {melody}. Format C4-E4-G4 F4-A4-C5"
        )

        chain=prompt | self.llm
        return chain.invoke({"melody":melody}).content.strip()

    #This function will generate a rhythm based on the melody. Rhythm is basically a list of durations.
    def generate_rythm(self,melody):
        prompt=ChatPromptTemplate.from_template(
            f"Suggest rythm duration (in beats) for this melody: {melody}.Format 1.0 0.5 0.5 2.0"
        )

        chain=prompt | self.llm
        return chain.invoke({"melody":melody}).content.strip()

    #This function will adapt the style of the melody, harmony and rhythm to the user's input.
    def adapt_style(self,style,melody,harmony,rhythm):
        prompt=ChatPromptTemplate.from_template(
            f"Adapt to {style} style: \n Melody: {melody} \n Harmony: {harmony} \n Rhythm: {rhythm} \n Output single string summary"
        )

        chain=prompt | self.llm
        return chain.invoke({
            "style":style,
            "melody":melody,
            "harmony":harmony,
            "rhythm":rhythm
        }).content.strip()