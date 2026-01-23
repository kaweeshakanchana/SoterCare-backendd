import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate 


def generate_ai_analysis(yesterday_data, today_data):
    print("AI Service: Thinking... (Calling OpenAI)")
    
   
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)

    template = """
    You are an AI Medical Assistant for 'SoterCare', an elderly monitoring system.
    
    TASK:
    Compare the patient's health data from Yesterday vs Today.
    Identify risks and provide a short summary for the caregiver.

    DATA:
    - Yesterday: {yesterday}
    - Today: {today}

    INSTRUCTIONS:
    1. Compare Heart Rate, Falls, and Mobility.
    2. If there are falls or high heart rate, mark it as HIGH RISK.
    3. Keep the tone professional but urgent if needed.
    4. Provide 3 specific bullet points: 'Observation', 'Risk Level', 'Action'.

    OUTPUT:
    Just return the text summary.
    """

    prompt = PromptTemplate(
        input_variables=["yesterday", "today"],
        template=template
    )

    chain = prompt | llm
    
    response = chain.invoke({
        "yesterday": str(yesterday_data),
        "today": str(today_data)
    })
    
    return response.content