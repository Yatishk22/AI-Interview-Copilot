import json

def clean_json(response: str):

    response = response.replace("```json", "")
    response = response.replace("```", "")
    response = response.strip()

    # JSON Object
    if "{" in response and "}" in response:
        start = response.find("{")
        end = response.rfind("}")
        obj = response[start:end+1]

        try:
            return json.loads(obj)
        except:
            pass

    # JSON Array
    if "[" in response and "]" in response:
        start = response.find("[")
        end = response.rfind("]")
        arr = response[start:end+1]

        return json.loads(arr)

    raise Exception("No valid JSON found.")