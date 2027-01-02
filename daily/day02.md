### 📖 Learn:

[x] Virtual environments: one clean box of packages per project (`python -m venv .venv`)
[x] What LangChain is: one simple interface for many different models and tools
- My understanding : a python framwork for creating llm agents and ai which give tools and helper functions
- From webiste : LangChain is an open source framework with a pre-built agent architecture and integrations for any model or tool, so you can build agents that adapt as fast as the ecosystem evolves.
[x] An LLM API is just a web request, and your API key is a password: keep it in a `.env` file
[x] Messages: the system message (the model's role and rules), your message and the AI's reply
[x] Settings: model name, temperature (0 means steady, higher means more creative) and max tokens

### 🛠️ Tasks:

1. **🎯 Challenge:** Create a virtual environment, install the packages and run the starter code. Then ask the same question with three different system messages: a patient teacher, a strict examiner and a friend who explains everything with cricket examples. Run one of them at temperature 0 and at temperature 1 and note what changes.

|persona|answer|
|-------|------|
|a patient teacher |An LLM is a computer program trained on massive amounts of text to understand language. <br><br> It predicts the most likely next word in a sequence to generate coherent responses.<br><br> Think of it as a very advanced autocomplete engine that can hold a conversation.|
|a strick examiner |An LLM is a computer program trained on massive amounts of text.<br><br> It learns patterns to predict the next word in a sequence. <br><br> This allows it to generate human-like responses to your questions.|
|a friend who explains everything with cricket examples|Think of an LLM as a cricket player who has read every match report ever written, so they know the rules and history perfectly.<br><br> They don’t actually understand the game, but they are incredibly good at predicting the next word based on what came before, like guessing the next ball.<br><br> It’s like a teammate who can bat, bowl, and field by mimicking patterns, but they might occasionally drop a catch or miss a simple run.|

2. **🧱 Project task:** Add `studybuddy/llm.py` with a `get_llm()` function that returns your chat model. Add `.env.example` (key names only), `.gitignore` (with `.env` and `.venv/` in it), `requirements.txt` and `daily/day02.md`.
3. **📤 Push to GitHub:** the files above. Check that `.env` is not in the commit.
4. **💼 Post on LinkedIn:** a screenshot of your first LLM reply and the funniest answer from your three system messages. Tag Indian Data Club and Codebasics and add the hashtag.
