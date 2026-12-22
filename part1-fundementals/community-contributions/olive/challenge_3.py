import os
from dotenv import load_dotenv
from google.genai import types
import utils

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# check if API keys are set
if not GEMINI_API_KEY:
    raise ValueError("Missing Gemini API key")
if not GROQ_API_KEY:
    raise ValueError("Missing Groq API Key")


# Normal model calling
message = "What is the average earnings of Microsoft"

#Tool usage
#function definition for gemeni
tools = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="get_finance_update",
            description="Fetch the average earnings of a company by company code",
            parameters=types.Schema(
                type="OBJECT",
                properties={
                    "company_code": types.Schema(
                        type="STRING",
                        description="company_code"
                    ),
                },
                required= ['company_code'],
            )
        )
    ]
)

response = utils.model_calling_using_tool(GEMINI_API_KEY, message, tools)
print(response.text)
print(response.__dict__)




