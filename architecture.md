
flowchart TD
    A["User Research Goal"] --> B["main.py"]
    B --> C["planner.py"]
    C --> D["Groq LLM<br/>llm_client.py"]
    D --> E["Research Plan"]
    E --> F["agent.py<br/>Tool Selection"]

    F --> G{"Choose Tool"}
    G --> H["web_search<br/>tools.py"]
    G --> I["calculator<br/>tools.py"]

    H --> J["Retry & Fallback<br/>agent.py"]
    I --> K["Tool Results"]
    J --> K

    K --> L["Final Research Report"]
    L --> M["report_generator.py"]
    M --> N["Markdown Report"]
    M --> O["JSON Report"]

    F -.-> P["tests/test_agent.py"]
