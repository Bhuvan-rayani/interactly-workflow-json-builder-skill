```mermaid
flowchart TD
    N0(["Greeting<br/><i>SAY</i>"])
    N1["Router<br/><i>AGENT</i>"]
    N2{{"Fetch appointments<br/><i>TOOL</i>"}}
    N3["Appointments agent<br/><i>AGENT</i>"]
    N4["Billing agent<br/><i>AGENT</i>"]
    N5(["Goodbye<br/><i>SAY</i>"])
    N0 --> N1
    N1 -->|"Router -> Appointments"| N2
    N2 --> N3
    N1 -->|"Router -> Billing"| N4
    N1 -->|"Router -> Goodbye"| N5
    N3 -->|"Appointments -> Router"| N1
    N4 -->|"Billing -> Router"| N1
    START(( )) --> N0
    classDef agent fill:#e6f4ea,stroke:#1e8e3e;
    classDef tool fill:#e8f0fe,stroke:#1a73e8;
    classDef say fill:#fef7e0,stroke:#f9ab00;
    class N0 say;
    class N1 agent;
    class N2 tool;
    class N3 agent;
    class N4 agent;
    class N5 say;
```
