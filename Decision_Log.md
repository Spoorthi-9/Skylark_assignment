# Skylark Drones - Monday.com BI Agent: Decision Log

## 1. Key Assumptions
* **Read-Only Data Access:** Assumed the agent operates in read-only mode to prevent unintended state changes on production Monday.com boards.
* **Date Normalization:** Assumed standard fiscal quarter alignments (Q1: Jan-Mar, Q2: Apr-Jun, etc.) when handling unparsed or fuzzy dates.
* **Currency Standard:** Assumed all commercial metrics in the Deals board are converted/treated as uniform local currency (INR/USD) unless explicitly stated.
* **Missing Value Fallbacks:** Unlabeled pipeline stages or sectors were grouped under `"Unspecified / Unknown"` rather than being dropped, preserving overall volume counts.

## 2. Trade-offs Chosen & Why
* **Architecture: Streamlit vs. Split React/Node Backend**
  * *Choice:* Streamlit single-stack framework.
  * *Reasoning:* Given the tight 6-hour timeline, Streamlit provided an immediate hosted web deployment (via Streamlit Community Cloud) with built-in state management, eliminating CORS issues and hosting overhead.
* **Integration: Direct GraphQL API vs. Full MCP Server**
  * *Choice:* Direct Monday.com v2 GraphQL API wrapper.
  * *Reasoning:* Direct GraphQL queries allow exact column mapping and customized data cleaning in pandas before passing structured data context into the LLM, reducing latency and token costs.
* **In-Memory Data Resilience Engine vs. Database ETL**
  * *Choice:* Real-time pandas normalization.
  * *Reasoning:* For board sizes (<50,000 items), real-time memory cleaning avoids database hosting friction while guaranteeing up-to-the-minute freshness.

## 3. Interpretation of "Leadership Updates"
We interpreted leadership updates as an automated executive summary tool. Founders do not just want answers to single queries—they need structured briefings for weekly updates. The implementation provides:
1. **Headline KPIs:** Combined sales pipeline + active operational work order health.
2. **Key Bottlenecks:** Highlighting delayed work orders alongside stuck deals.
3. **Data Quality Caveats:** Explicitly listing missing data to maintain trust during decision-making.

## 4. What We Would Do Differently With More Time
1. **Semantic Caching:** Cache Monday API schema and responses via Redis to minimize API limit usage.
2. **Natural Language to GraphQL:** Implement LLM-generated dynamic GraphQL filters for ultra-large boards exceeding 10,000+ items.
3. **Automated Monday Updates:** Allow the agent to post generated leadership summaries directly as a update comment on a master "Leadership Sync" board item.