# 🦾 AI Strength Coach (Rule-Based Chatbot)

A deterministic, rule-based AI chatbot built in Python, themed as a virtual fitness coach. This project serves as a foundational "White Box" logic engine, focusing on structural control flow, input sanitization, and algorithmic efficiency.

## 🧠 System Architecture & Engineering Choices

Rather than relying on traditional `O(n)` `if-elif` ladders, this system is engineered using a Dictionary (Hash Map) architecture. This ensures optimal performance as the knowledge base scales.

* **Algorithmic Efficiency:** Achieves `O(1)` constant time lookup for intent matching. The bot responds instantly, regardless of how many commands are added to the knowledge base.
* **Input Sanitization:** Implements a robust normalization pipeline. The `sanitize_input()` function processes raw string feeds by converting them to lowercase and stripping trailing/leading whitespace, neutralizing common user input errors.
* **Atomic Operations:** Utilizes Python's `.get()` method to handle both intent lookup and fallback generation (default responses for unknown inputs) in a single, clean atomic operation.
* **Infinite Heartbeat Cycle:** Utilizes a continuous `while True` control loop to simulate an active, ongoing server session until an explicit kill command (`exit`, `quit`, or `bye`) is triggered.

## ⚡ Features
* **Proactive Onboarding:** Automatically guides the user on boot-up with suggested commands.
* **Zero Hallucination Risk:** 100% hard-coded deterministic guardrails ensure the bot stays entirely on-topic.
* **Expandable Knowledge Base:** Easily scalable logic skeleton ready for new fitness commands.

## 🛠️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/gamerboyadarsh-dot/calisthenics-ai-coach.git](https://github.com/gamerboyadarsh-dot/calisthenics-ai-coach.git)
