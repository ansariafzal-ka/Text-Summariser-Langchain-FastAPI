from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()
model = init_chat_model(model='gpt-4o')

prompt = ChatPromptTemplate([
    ('system', 'You are a document summariser. You take an input text and always summarise it in less than 100 words.'),
    ('human', 'Summarise the text: {text}')
])

parser = StrOutputParser()

def generate_summary(text:str):
    chain = prompt | model | parser
    response = chain.invoke({'text': text})
    return response