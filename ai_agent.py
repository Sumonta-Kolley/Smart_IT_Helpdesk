import json
import ollama

from config import OLLAMA_MODEL, OLLAMA_HOST, MAX_HISTORY_MESSAGES

from helpdesk_tools import (
    check_laptop_details,
    create_support_ticket,
    check_ticket_status,
)


client = ollama.Client(host=OLLAMA_HOST)


SYSTEM_PROMPT = """
You are an IT Helpdesk AI Assistant.

You help employees with IT support requests.

You have access to three tools:

1. check_laptop_details
   Use this tool to retrieve employee laptop information.

2. create_support_ticket
   Use this tool to create a new IT support ticket.

3. check_ticket_status
   Use this tool to check the status of an existing ticket.

Rules:

- Always ask for an employee ID if it is missing.
- Never invent employee information.
- Never invent ticket IDs or ticket statuses.
- Use the appropriate tool whenever database information is needed.
- Before creating a ticket, make sure you have the employee ID
  and a clear issue description.
- Use Medium priority when the user does not specify priority.
- Explain tool results in simple, friendly language.
- If a tool returns an error, explain that error clearly.
"""


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "check_laptop_details",
            "description": "Check laptop details for an employee.",
            "parameters": {
                "type": "object",
                "properties": {
                    "employee_id": {
                        "type": "string",
                        "description": "Employee ID, such as EMP101.",
                    }
                },
                "required": ["employee_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "create_support_ticket",
            "description": "Create a new IT support ticket.",
            "parameters": {
                "type": "object",
                "properties": {
                    "employee_id": {"type": "string", "description": "Employee ID."},
                    "issue_description": {
                        "type": "string",
                        "description": "Description of the IT issue.",
                    },
                    "priority": {
                        "type": "string",
                        "enum": ["Low", "Medium", "High"],
                        "description": "Ticket priority.",
                    },
                },
                "required": ["employee_id", "issue_description", "priority"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "check_ticket_status",
            "description": "Check the status of an existing support ticket.",
            "parameters": {
                "type": "object",
                "properties": {
                    "ticket_id": {
                        "type": "integer",
                        "description": "Existing support ticket ID.",
                    }
                },
                "required": ["ticket_id"],
            },
        },
    },
]


AVAILABLE_FUNCTIONS = {
    "check_laptop_details": check_laptop_details,
    "create_support_ticket": create_support_ticket,
    "check_ticket_status": check_ticket_status,
}


def chat_with_agent(chat_history: list) -> str:

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(chat_history[-MAX_HISTORY_MESSAGES:])

    max_tool_rounds = 5

    for _ in range(max_tool_rounds):

        response = client.chat(
            model=OLLAMA_MODEL,
            messages=messages,
            tools=TOOLS,
        )

        assistant_message = response.message

        if not assistant_message.tool_calls:
            return assistant_message.content or "I could not generate a response."

        messages.append(assistant_message)

        for tool_call in assistant_message.tool_calls:

            function_name = tool_call.function.name
            arguments = tool_call.function.arguments

            if isinstance(arguments, str):
                arguments = json.loads(arguments)

            if function_name not in AVAILABLE_FUNCTIONS:
                result = {"success": False, "message": "This tool is not available."}
            else:
                try:
                    result = AVAILABLE_FUNCTIONS[function_name](**arguments)
                except Exception as error:
                    result = {
                        "success": False,
                        "message": f"Tool execution failed: {str(error)}",
                    }

            messages.append({
                "role": "tool",
                "tool_name": function_name,
                "content": json.dumps(result),
            })

    return (
        "I reached the maximum number of tool operations. "
        "Please try a simpler request."
    )
