# Skylark Drones - Monday.com Business Intelligence Agent

An AI-powered Business Intelligence agent designed for founders and executives to query messy, multi-board data from Monday.com (Deals & Work Orders).

## Features
- **Dynamic Monday.com Integration:** Queries boards directly via GraphQL v2 API.
- **Data Resilience Engine:** Normalizes messy currencies, dates, and sector names on the fly.
- **Conversational BI Interface:** Powered by GPT-4o with cross-board context synthesis.
- **Leadership Briefing Generator:** Creates structured update memos for leadership syncs.

## Quick Setup

### 1. Clone & Install Dependencies
```bash
git clone <your-repo-link>
cd Skylark_assignment
pip install -r requirements.txt
# 🛸 Skylark Drones - Business Intelligence Agent
> Founder-Level Intelligence Agent for Multi-Board Monday.com Analytics & Leadership Updates

A full-stack, AI-powered Business Intelligence agent designed to help executives and founders query messy, multi-board operational and sales data across Monday.com boards (Deals & Work Orders).

---

## 🏗️ System Architecture

The application follows a decoupled full-stack architecture running on a unified Python backend engine, integrating directly with Monday.com's GraphQL API and Groq's LLM inference engine.

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                              FRONTEND LAYER                                 │
│                                                                             │
│   Streamlit Web Client (Conversational UI, Leadership Brief, Data Health)   │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                              BACKEND ENGINE                                 │
│                                                                             │
│  ┌─────────────────────────┐    ┌────────────────────────────────────────┐  │
│  │    monday_client.py     │    │            data_cleaner.py             │  │
│  │ (GraphQL v2 Connector)  │───>│      (Data Resilience & Normalizer)    │  │
│  └─────────────────────────┘    └───────────────────┬────────────────────┘  │
│                                                     │                       │
│                                                     ▼                       │
│                                 ┌──────────────────────────────────────┐    │
│                                 │               agent.py               │    │
│                                 │     (Groq / Llama 3.3 70B Engine)    │    │
│                                 └──────────────────────────────────────┘    │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │
                     ┌─────────────────┴─────────────────┐
                     ▼                                   ▼
         ┌───────────────────────┐           ┌───────────────────────┐
         │     Monday.com API    │           │     Groq LLM API      │
         │   (GraphQL Endpoint)  │           │ (llama-3.3-70b Engine)│
         └───────────────────────┘           └───────────────────────┘


Monday.com Setup Instructions
To run this agent, you must import the two provided CSV datasets into Monday.com as separate boards.

1. Create Boards
Log into your Monday.com Workspace.

Click + Add -> New Board -> Name it Deals.

Import the Deal Funnel CSV file into this board.

Click + Add -> New Board -> Name it Work Orders.

Import the Work Order Tracker CSV file into this board.

2. Extract Board IDs
Open the Deals board in your browser. Copy the numerical Board ID from the URL:
https://yourworkspace.monday.com/boards/5030221757 ➔ Deals Board ID: 5030221757

Open the Work Orders board and copy its ID from the URL in the same way.

🛠️ Local Installation & Run Guide
Prerequisites
Python 3.10+

Monday.com API Personal Access Token

Groq API Key (Free at console.groq.com)

Steps:
1) Clone the repository
2)Install dependencies
3)Configure Environment variables
4)Launch the application


