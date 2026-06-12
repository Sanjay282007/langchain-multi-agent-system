# LangGraph Multi-Agent Systems 🕸️

![LangGraph](https://img.shields.ok/badge/framework-LangGraph-orange.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![Type Safety](https://img.shields.io/badge/type--safety-TypedDict-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 📖 Project Overview
This repository showcases the power of **State-Driven AI Workflows** using LangGraph. Unlike traditional linear chains, these systems utilize cyclical graphs, shared state, and conditional routing to solve complex engineering tasks that require human-like reasoning and iterative refinement.

## 🚀 Problem Statement
Linear LLM chains are fragile and lack the ability to "backtrack" or "review" their own work. Real-world business processes (like hiring or software planning) are cyclical and non-linear. This project demonstrates how to build resilient AI systems that can route tasks, manage complex state, and self-correct via conditional feedback loops.

## ✨ Features
- **StateGraph Orchestration**: Full control over the execution flow of multiple LLM agents.
- **TypedDict State Management**: Ensures structural integrity of shared data across node transitions.
- **Conditional Routing**: Dynamic path selection based on agent output (e.g., routing a user to 'Billing' vs 'Technical Support').
- **Checkpointing**: In-memory persistence for multi-turn conversations using `InMemorySaver`.

## 📂 Folder Structure
```text
LangGraph-MultiAgent-Systems/
├── hr_interviewer/           # Conversational hiring simulation
├── software_agency/          # Project planning & architectural design
├── startup_validator/        # Market & Risk analysis workflow
├── customer_support_router/  # Conditional routing implementation
├── student_learning_coach/   # Personalized educational roadmap
├── interview_analyzer/       # Post-interview evaluation
├── diagrams/                 # Mermaid and PNG graph visualizations
├── requirements.txt
└── README.md
```

## 🛠️ Technologies Used
- **Core**: LangGraph, LangChain.
- **Models**: Google Gemini 2.0, GPT-4o-mini.
- **State**: Python `TypedDict`, `Annotated` operators.

## 🏗️ Architecture Explanation
The system architecture revolves around the **Node-Edge-State** paradigm:
1. **State**: A central dictionary that all agents read from and write to.
2. **Nodes**: Specialized agents (e.g., `JD Analyst`, `Architect`) that perform specific transformations on the state.
3. **Edges**: The logic that defines how execution moves between nodes, including **Conditional Edges** that use LLM logic to decide the next step.

## 🔧 Installation & Setup
```bash
pip install -r requirements.txt
# Configure GEMINI_API_KEY in .env
python software_agency/main.py
```

## 🔮 Future Improvements
- [ ] Add persistent SQL storage for state checkpoints.
- [ ] Implement a Web-based visualizer for the graph execution.
- [ ] Integration with LangSmith for workflow debugging.

## 📜 License
MIT License.
