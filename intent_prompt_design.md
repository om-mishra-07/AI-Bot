# Intent Prompt Design

System prompt enforces JSON-only output:

```json
{"tool":"<name>","parameters":{},"confidence":0.0,"reasoning":"..."}
```

Fallback sequence:
1. Direct JSON parse
2. Regex object extraction
3. Markdown fence cleanup
4. Fallback to direct response

Workflow matching is checked before LLM parsing using Jaccard similarity.
