import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Set your API Key
os.environ["GROQ_API_KEY"] = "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"
ANTHROPIC_API_KEY="your-key-here"

def get_ai_report(file_name, complexity, churn):
    my_new_key = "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"
    # Initialize the Groq model through LangChain
    # We use llama-3.3-70b because it's the smartest one available on Groq
    model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.2,groq_api_key=my_new_key)

    # Create a structured prompt
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Predictive Engineering Architect. Analyze code risk based on metrics."),
        ("user", "File: {file_name}\nComplexity: {complexity}\nChurn: {churn}\n\nPredict the failure risk in 3 short bullet points.")
    ])

    # Create a simple chain
    chain = prompt | model | StrOutputParser()
    
    try:
        print(f"📡 LangChain is consulting Groq for {file_name}...")
        return chain.invoke({
            "file_name": file_name, 
            "complexity": complexity, 
            "churn": churn
        })
    except Exception as e:
        return f"❌ LangChain Error: {str(e)}"

# Quick test logic
if __name__ == "__main__":
    print(get_ai_report("app.py", 22, 14))