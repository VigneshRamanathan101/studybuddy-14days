### 📖 Learn:

- What is an AI agent: an LLM that can use tools, make decisions and take steps to reach a goal, not just answer a question
- Chatbot vs AI agent: a chatbot replies, an agent acts. This is what you build over the next 14 days
- AI, machine learning, deep learning and Generative AI: four circles, each inside the last. The agent sits on top of them
- What an LLM does: it predicts the next token (a small piece of a word), one token at a time
- How models like ChatGPT and Llama are trained: pre-training on huge amounts of text, then instruction tuning, then human feedback (RLHF)
- Tokens and the context window: how much text a model can read at once
- What LLMs are bad at: they can sound confident and still be wrong (hallucination)
- A short history: from GPT-2 to today's chat assistants, open models (Llama, Gemma, Mistral) and closed models (GPT, Gemini, Claude)

# AI Agent Fundamentals

An **AI agent** is a system powered by a Large Language Model (LLM) that can reason, call external tools, decide what to do next, and execute multi-step actions toward a goal—rather than just returning a single text reply. Over a 14-day build, the shift from "prompt in, text out" to "goal in, loop of actions out" is the core architecture you are putting together.

---

## 1. AI Agents vs. Chatbots

A standard chatbot waits for a message and responds. An agent runs in a **loop**: observe the goal, plan or pick a tool, execute the action, read the result, and repeat until the task is done (or needs human approval).

| Dimension | Chatbot | AI Agent |
| :--- | :--- | :--- |
| **Primary behavior** | Replies to prompts | Plans, calls tools, and acts |
| **Execution** | Single turn (or conversational turns) | Multi-step loop with intermediate state |
| **External reach** | Mostly text generation | APIs, code runners, search, files, DBs |
| **Failure mode** | Bad or outdated answer | Wrong tool call, infinite loop, side effects |

<img src="assets/image.png" width="200%" alt="Description">

---

## 2. The Four Nested Circles (and Where Agents Sit)

Think of the field as concentric layers where each inner circle is a specialization of the one around it:

1. **Artificial Intelligence (AI):** Any technique that lets computers mimic human reasoning or decision-making.
2. **Machine Learning (ML):** AI that learns patterns from data instead of relying purely on hand-written rules.
3. **Deep Learning (DL):** ML built on multi-layer neural networks capable of handling unstructured data like text, audio, and images.
4. **Generative AI:** Deep learning models trained to *create* new content (text, code, images, audio), with LLMs as the text/code workhorse.

**AI agents sit on top** as an orchestration layer—combining a generative model with memory, tool schemas, routing logic, and guardrails.

---

## 3. What an LLM Actually Does

Under the hood, an LLM does not "look up" paragraphs from a database. It takes your input, chops it into **tokens** (sub-word chunks like `"agent"`, `"_ing"`, or punctuation), and predicts the probability distribution for the **next token**, one step at a time. Fluency comes from modeling statistical and structural relationships across billions of sequences.

---

## 4. How Models Like ChatGPT and Llama Are Trained

Modern assistants usually go through three major stages:

1. **Pre-training:** Self-supervised next-token prediction across massive text (and often code/multimodal) corpora to build broad world knowledge and syntax.
2. **Instruction tuning (SFT):** Fine-tuning on curated prompt–response demonstrations so the model follows tasks instead of merely continuing raw documents.
3. **Human feedback / preference alignment (RLHF & variants):** Ranking or comparing outputs against human (or AI-judge) preferences to improve helpfulness, formatting, tone, and refusal behavior.

---

## 5. Tokens and the Context Window

* **Tokens:** The billing and compute unit of LLMs (roughly ~3/4 of a word in English, though code, numbers, and non-English scripts tokenize differently).
* **Context window:** The maximum number of tokens the model can hold in working memory at once—system prompt, conversation history, retrieved docs, tool outputs, and its own draft response combined. If a task exceeds that budget, early details get truncated, compressed, or lost in retrieval.

---

## 6. What LLMs Are Bad At (Hallucinations)

Because decoding optimizes for plausible next tokens rather than verified truth, LLMs can **hallucinate**: inventing citations, APIs, numbers, or facts while maintaining a completely confident tone. In agentic systems, this is doubly dangerous because a hallucinated parameter can trigger a real side effect. Mitigations include grounding (RAG/search), strict schemas, deterministic checks, and human-in-the-loop gates.

---

## 7. Short History & Open vs. Closed Models

From **GPT-2** (which demonstrated surprisingly coherent continuation at scale and popularized caution around release) through **InstructGPT / ChatGPT**, modern assistants paired strong base models with post-training, tool calling, and reasoning loops.

* **Closed (proprietary) models**—such as **GPT**, **Gemini**, and **Claude**—are primarily accessed via vendor APIs or hosted apps, keeping weights and much of the post-training recipe private while emphasizing frontier capability and managed safety.
* **Open / open-weight models**—such as **Llama**, **Gemma**, and **Mistral**—release weights (subject to each license) so teams can self-host, inspect behavior, fine-tune on private data, or control latency and residency.