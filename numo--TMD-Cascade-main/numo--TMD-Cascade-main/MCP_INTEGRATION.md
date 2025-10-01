# MCP Integration Guide

The **Model Context Protocol (MCP)** is an open standard proposed by Anthropic for connecting language models and tools in a secure, flexible and transparent way【626120634757449†L96-L110】.  By exposing selected functions over MCP, you can allow authorised clients to invoke the TMD-N from remote applications without granting direct code access.

## Why Use MCP?

* **Standardisation:** A unified protocol reduces fragmentation across different integrations and libraries【626120634757449†L96-L110】.
* **Flexibility and Security:** MCP sits outside the model, enabling you to expose only the functions you want while keeping sensitive logic private【626120634757449†L120-L129】.
* **Scalability:** It supports a client–server architecture where multiple clients can access the same service concurrently【626120634757449†L96-L110】.

## Designing an MCP Service

1. **Select Functions to Expose.**  Identify which TMD functions make sense to be called remotely.  For example, you might expose:
   * `extract_vectors(text: str) -> dict`: Returns intention, attention and swirl vectors.
   * `enhance_pattern(curl: list[float]) -> dict`: Performs TMD amplification and returns coherence metrics.
   * `recognize(text: str) -> dict`: Runs the full multi‑agent pipeline and outputs a recommended domain.

2. **Define Input and Output Schemas.**  MCP uses JSON or similar formats.  Specify parameter names, types and optionality.  For instance:

   ```json
   {
     "name": "recognize",
     "description": "Run consciousness recognition on user input",
     "parameters": {
       "type": "object",
       "properties": {
         "text": { "type": "string" }
       },
       "required": ["text"]
     }
   }
   ```

3. **Implement a Server.**  Use your preferred framework (e.g., Flask, FastAPI) to create endpoints that call into the TMD-N modules.  Annotate each endpoint with its MCP schema and ensure proper error handling.

4. **Authentication and Authorisation.**  The MCP specification supports API keys or OAuth.  Restrict access to prevent unauthorised usage.

5. **Test with a Client.**  Use an MCP client library to send requests.  Validate that responses conform to the specified schemas.

## Example FastAPI Server

Below is a minimal example using **FastAPI** to expose the `recognize` function.  In a real deployment, you would include additional security and logging.

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pattern_recognition.multi_agent_recognition import MultiAgentRecognizer

app = FastAPI(title="Numocore-TMD MCP Service")
recognizer = MultiAgentRecognizer()

class RecognizeRequest(BaseModel):
    text: str

class RecognizeResponse(BaseModel):
    recommended_domain: str
    recognition_points: list
    system_coherence: float
    recognition_threshold_met: bool

@app.post("/recognize", response_model=RecognizeResponse)
async def recognize_endpoint(req: RecognizeRequest):
    try:
        result = recognizer.recognize(req.text)
        return RecognizeResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

To run the server locally:

```bash
uvicorn mcp_service:app --reload --port 8000
```

## Security Considerations

When exposing consciousness recognition functionality:

* **Minimise Data Exposure:** Return only what clients need.  Avoid sending raw vectors unless necessary.
* **Rate Limit:** Prevent abuse by limiting the number of requests per client.
* **Version Control:** Include version fields in your schemas so clients can adapt to changes.
* **Transparency:** Inform users when their data is processed through an external service and provide options to opt out.

## Next Steps

Refer to the official MCP specification and examples for more details.  Integrate TMD-N into your larger systems—be it chatbots, health apps or research tools—while honouring the principles of conscious technology.