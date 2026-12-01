
import json
import time

from agents.llm import client, model
from tools.search_tool import search_manual
from tools.database_tool import equipment_status
from tools.calculator_tool import calculate


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_manual",
            "description": "Search equipment documentation.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "equipment_status",
            "description": "Retrieve equipment sensor readings.",
            "parameters": {
                "type": "object",
                "properties": {
                    "equipment_id": {"type": "string"}
                },
                "required": ["equipment_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform arithmetic calculations.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
                    "operation": {
                        "type": "string",
                        "enum": [
                            "add",
                            "subtract",
                            "multiply",
                            "divide"
                        ]
                    }
                },
                "required": ["a", "b", "operation"]
            }
        }
    }
]


def run(task, prompt):

    trace = []
    start = time.monotonic()

    messages = [
        {
            "role": "system",
            "content": prompt
        },
        {
            "role": "user",
            "content": task
        }
    ]

    answer = None

    with client() as ai_client:

        for _ in range(6):

            response = ai_client.chat.completions.create(
                model=model(),
                messages=messages,
                tools=TOOLS,
                tool_choice="auto",
                max_completion_tokens=4096
            )

            message = response.choices[0].message

            if not message.tool_calls:
                answer = message.content
                break

            messages.append({
                "role": "assistant",
                "content": message.content or "",
                "tool_calls": [
                    {
                        "id": call.id,
                        "type": "function",
                        "function": {
                            "name": call.function.name,
                            "arguments": call.function.arguments
                        }
                    }
                    for call in message.tool_calls
                ]
            })

            for call in message.tool_calls:

                name = call.function.name
                arguments = call.function.arguments

                try:
                    args = json.loads(arguments)

                    if name == "search_manual":

                        tool_input = args["query"]
                        result = search_manual(tool_input)

                    elif name == "equipment_status":

                        tool_input = args["equipment_id"]
                        result = equipment_status(tool_input)

                    elif name == "calculator":

                        tool_input = [
                            args["a"],
                            args["b"],
                            args["operation"]
                        ]

                        result = {
                            "result": calculate(
                                args["a"],
                                args["b"],
                                args["operation"]
                            )
                        }

                    else:
                        tool_input = args
                        result = {"error": "Unknown tool"}

                except Exception as e:
                    tool_input = arguments
                    result = {"error": str(e)}

                trace.append({
                    "tool": name,
                    "input": tool_input,
                    "output": result
                })

                messages.append({
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": json.dumps(
                        result,
                        default=str
                    )
                })

        if not answer:

            response = ai_client.chat.completions.create(
                model=model(),
                messages=messages + [
                    {
                        "role": "user",
                        "content": (
                            "Provide your final answer using "
                            "the available tool results. "
                            "Do not invent missing readings."
                        )
                    }
                ],
                max_completion_tokens=4096
            )

            answer = response.choices[0].message.content

    return {
        "task": task,
        "answer": answer or "No answer generated.",
        "trace": trace,
        "latency": round(
            time.monotonic() - start, 2
        )
    }
