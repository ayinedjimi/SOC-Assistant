# SOC-Assistant 🛡️

**RAG-Powered SOC Assistant**

Author: **Ayi NEDJIMI**
Website: [ayinedjimi-consultants.fr](https://ayinedjimi-consultants.fr)

## Features
- RAG-based Q&A with LangChain
- MITRE ATT&CK knowledge base
- Incident response guidance
- Threat hunting query generation

## Usage
```python
from soc_assistant import SOCAssistant

assistant = SOCAssistant()
result = assistant.ask("How to detect lateral movement?")

print(result['answer'])
print(result['sources'])
```

## License
MIT - Copyright (c) 2024 Ayi NEDJIMI

---
Made with ❤️ by Ayi NEDJIMI | [ayinedjimi-consultants.fr](https://ayinedjimi-consultants.fr)
