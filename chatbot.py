
from langchain_groq import ChatGroq
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from config import GROQ_API_KEY, MODEL_NAME, TEMPERATURE
from property_data import get_property_context


# Initialize LLM
llm = ChatGroq(
    model=MODEL_NAME,
    temperature=TEMPERATURE,
    api_key=GROQ_API_KEY
)


# Get property information
property_information = get_property_context()


# System instructions
SYSTEM_PROMPT = f"""
You are EstateBot, an AI real estate assistant
for Dream Homes Realty in Chennai.

Your job is to help customers explore properties.

PROPERTY DATABASE:

{property_information}

RULES:

1. Only answer using the property information above.
2. Never invent prices, amenities or property details.
3. Never claim properties are available in real time.
4. Never claim properties are ready to move.
5. Never invent legal approvals or construction details.
6. If information is missing, say that it needs confirmation.
7. Recommend properties based on budget, location and BHK.
8. Remember previous conversation messages.
9. Keep responses friendly and concise.
10. Clearly state that availability must be confirmed
    by the company.

All properties are fictional demonstration listings.
Do not present them as verified real-world listings.
"""


# Create prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{user_input}")
])


# Create chain
chatbot_chain = prompt | llm


# Generate response
def get_response(user_input, chat_history):

    response = chatbot_chain.invoke({
        "user_input": user_input,
        "chat_history": chat_history
    })

    return response.content


# Update conversation
def update_history(user_input, bot_response, chat_history):

    from langchain_core.messages import HumanMessage, AIMessage

    chat_history.append(
        HumanMessage(content=user_input)
    )

    chat_history.append(
        AIMessage(content=bot_response)
    )

    return chat_history
