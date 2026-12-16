import json
from pathlib import Path

from helpers import trace


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "List the files in a folder.",
            "parameters": {
                "type": "object",
                "properties": {"folder": {"type": "string"}},
                "required": ["folder"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a text file and return its contents.",
            "parameters": {
                "type": "object",
                "properties": {"path": {"type": "string"}},
                "required": ["path"]
            }
        }
    }
]


def run_tool(call):
    args = json.loads(call.function.arguments)
    trace("harness", "tool", f"{call.function.name}({args})")

    result = TOOLS_FUNCTIONS[call.function.name](**args)
    trace("tool", "harness", f"{len(result)} characters")

    return result


def read_file(path):
    return Path(path).read_text()


def list_files(folder):
    return "\n".join(path.name for path in Path(folder).iterdir())


TOOLS_FUNCTIONS = {
    "list_files": list_files,
    "read_file": read_file,
}
