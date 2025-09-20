Berlin Multi-agent Travel Assistant 🏛️

A multi-agent system built with LangChain and LangGraph that provides comprehensive travel information and accommodation booking services for Berlin. This project demonstrates advanced AI agent orchestration, RAG (Retrieval-Augmented Generation), and multi-source data integration.


![img.png](img.png)

🎯 Project Overview

This system uses a router-based architecture with specialized agents to handle different aspects of Berlin travel planning:

Travel Information: Leverages Wikivoyage data with vector embeddings for semantic search

Accommodation Booking: Integrates hotel database and BnB mock services

Intelligent Routing: Automatically classifies and directs user queries to appropriate agents

🏗️ Architecture

User Query → Router Agent → [Travel Info Agent | Accommodation Agent] → Tools & Data Sources → Response

Router Agent: Entry point that classifies queries using LangGraph

Berlin Travel Info Agent: RAG pipeline with Wikivoyage embeddings

Berlin Accommodation Agent: Multi-source booking with Hotels DB + BnB mock service

🔧 Key Components
🤖 Models & Embeddings

LLM: Gemma (Local deployment)
Embeddings: BAAI embedding model (Local)

📊 Data Sources

Wikivoyage: Berlin travel information scraped and embedded

SQLite Database: Hotels and hotel offers tables

JSON Mock Service: BnB availability and pricing

🛠️ Tools & Services

Travel Info Tool: Vector-based semantic search over Berlin content

Hotel Booking Tool: SQL database queries for hotel availability

BnB Booking Tool: Mock service for alternative accommodations



# Install dependencies
pip install -requirements.txt

# Set up the database
sqlite3 db/hotels.db < db/schema.sql

# Configure local models in mains.py or use OpenAI API


Usage

python multi-agent.py


🌟 Features

✅ Intelligent Query Routing: Automatic classification of travel vs. accommodation queries

✅ Semantic Search: Vector-based Berlin travel information retrieval

✅ Multi-source Booking: Hotel database + BnB mock service integration

✅ Local Model Support: No external API dependencies

✅ Extensible Architecture: Easy to add new agents and data sources


🎓 Educational Value
Perfect for learning:

* Multi-agent system design

* RAG implementation patterns

* LangChain tool development

* LangGraph state management

* Local model integration

* Travel domain applications

This is a learning project focused on multi-agent systems and Berlin travel assistance. Feel free to extend with additional agents, data sources, or features!

🚀 Future Development

Planned Enhancements

🌤️ Weather Forecast Agent

* MCP Server Integration: Create a Model Context Protocol (MCP) server to add a dedicated weather forecast agent

* Real-time Weather Data: Integrate with weather APIs for current conditions and forecasts