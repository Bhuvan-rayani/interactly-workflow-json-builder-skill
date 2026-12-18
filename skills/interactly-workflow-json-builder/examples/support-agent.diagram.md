```mermaid
flowchart TD
    N0(["Greeting<br/><i>SAY</i>"])
    N1["Support assistant<br/><i>AGENT</i>"]
    N2{{"Fetch order<br/><i>TOOL</i>"}}
    N3(["Goodbye<br/><i>SAY</i>"])
    N0 --> N1
    N1 -->|"Look up order"| N2
    N2 --> N1
    N1 -->|"Finish call"| N3
    START(( )) --> N0
    classDef agent fill:#e6f4ea,stroke:#1e8e3e;
    classDef tool fill:#e8f0fe,stroke:#1a73e8;
    classDef say fill:#fef7e0,stroke:#f9ab00;
    class N0 say;
    class N1 agent;
    class N2 tool;
    class N3 say;
```
