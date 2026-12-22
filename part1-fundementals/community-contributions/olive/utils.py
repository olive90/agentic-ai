from google import genai
from groq import Groq
from google.genai import types
import yfinance as yf


def optimizer(api_key, message):
    genai_client = genai.Client(api_key=api_key)

    messages = [{"role": "user", "content": message}]

    # Convert OpenAI-style messages to Gemini format
    system_prompt = ""
    conversation = []

    for msg in messages:
        if msg["role"] == "system":
            system_prompt = msg["content"]
        elif msg["role"] == "user":
            conversation.append(msg["content"])

    response = genai_client.models.generate_content(
        model="gemini-2.5-flash",
        contents=conversation,
        config={"system_instruction": system_prompt} if system_prompt else None
    )

    ticket = response.text
    return ticket

def evaluator(api_key, message):
    groq_client = Groq(api_key=api_key)

    messages = [{"role": "user", "content": message}]

    # using groq
    groq_response = groq_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )
    quality = groq_response.choices[0].message.content
    return quality


def structured_output(api_key, message, response_model):
    genai_client = genai.Client(api_key=api_key)

    messages = [{"role": "user", "content": message}]

    # Convert OpenAI-style messages to Gemini format
    system_prompt = ""
    conversation = []

    for msg in messages:
        if msg["role"] == "system":
            system_prompt = msg["content"]
        elif msg["role"] == "user":
            conversation.append(msg["content"])

    response = genai_client.models.generate_content(
        model="gemini-2.5-flash",
        contents=conversation,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=response_model
        )
    )

    result = response.parsed
    return result

def model_calling_using_tool(api_key, message, tools):
    genai_client = genai.Client(api_key=api_key)
    messages = [{"role": "user", "content": message}]

    # Convert OpenAI-style messages to Gemini format
    system_prompt = ""
    conversation = []

    for msg in messages:
        if msg["role"] == "system":
            system_prompt = msg["content"]
        elif msg["role"] == "user":
            conversation.append(msg["content"])

    response = genai_client.models.generate_content(
        model="gemini-2.5-flash",
        contents=conversation,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[tools]
        )
    )
    # Format the tool call response from the LLM
    tool_call = response.candidates[0].content.parts[0]
    args = tool_call.function_call.args
    result = get_finance_update(args['company_code'])

    # Append response of the tool into the message list
    imput_message = types.Content(
        role="user",
        parts=[types.Part(text=conversation[0])]
    )

    function_response = types.Content(
        role="user",
        parts=[
            types.Part.from_function_response(
                name=tool_call.function_call.name,
                response={
                    "result": result
                }
            )
        ]
    )
    # Pass the message list into the model
    response_2 = genai_client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            imput_message,
            response.candidates[0].content,
            function_response
        ],
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[tools]
        )
    )
    return  response_2

def get_finance_update(company_code):
    dat = yf.Ticker(company_code)
    return dat.calendar['Earnings Average']
