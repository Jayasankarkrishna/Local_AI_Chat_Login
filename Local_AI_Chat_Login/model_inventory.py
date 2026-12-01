"""Read local Ollama model names and capabilities without loading their weights."""
import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BASE_URL = "http://localhost:11434"


def request_json(path, payload=None):
    body = None if payload is None else json.dumps(payload).encode("utf-8")
    request = Request(
        BASE_URL + path, data=body,
        headers={"Content-Type": "application/json"},
    )
    with urlopen(request, timeout=5) as response:
        return json.load(response)


def list_models():
    inventory = []
    for model in request_json("/api/tags").get("models", []):
        name = model["name"]
        capabilities = []
        try:
            capabilities = request_json("/api/show", {"model": name}).get("capabilities", [])
        except HTTPError:
            # Older Ollama releases may omit capability information.
            pass
        if not capabilities:
            if name.split(":")[0] == "all-minilm":
                capabilities = ["embedding"]
            elif name.split(":")[0] == "qwen2.5":
                capabilities = ["completion"]
        inventory.append({
            "name": name,
            "size": int(model.get("size", 0)),
            "chat": "completion" in capabilities,
            "embedding": "embedding" in capabilities,
        })
    return inventory
