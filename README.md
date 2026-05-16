# BBOT - Simple AI Chatbot 

A simple yet intelligent conversational chatbot built with Python, NLTK, and scikit-learn. BBOT uses natural language processing and machine learning to understand user intents and provide contextually appropriate responses.

## Features

- **Intent Recognition**: Understands 40+ different user intents including greetings, farewells, questions about identity, capabilities, and more
- **Natural Language Processing**: Uses NLTK for text preprocessing, tokenization, stemming, and stopword removal
- **TF-IDF Vectorization**: Employs TF-IDF (Term Frequency-Inverse Document Frequency) for text vectorization
- **Cosine Similarity Matching**: Uses cosine similarity to find the best matching intent for user input
- **Multi-Intent Support**: Covers a wide range of intents:
  - Greetings and farewells
  - Affection and compliments
  - Apologies and gratitude
  - Mood and well-being inquiries
  - Jokes and riddles
  - General help and clarification
  - And 30+ more intents

## Requirements

- Python 3.7+
- nltk
- scikit-learn
- numpy

## Installation

1. Clone or download this repository:
```bash
git clone <repository-url>
cd Simple_Chat_Bot
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv .venv
```

3. Activate the virtual environment:
   - On Windows:
   ```bash
   .venv\Scripts\activate
   ```
   - On macOS/Linux:
   ```bash
   source .venv/bin/activate
   ```

4. Install required packages:
```bash
pip install nltk scikit-learn numpy
```


## Usage

Run the chatbot with:
```bash
python chatbot.py
```

The chatbot will greet you and wait for input. Simply type your message and press Enter to interact with BBOT:

```
BBOT: Hi! How can I assist you today? (Type 'exit' to quit)
You: Hello!
BBOT: Hello! How can I help you today?
You: Tell me a joke
BBOT: Why did the AI go to school? To improve its learning models! 😄
You: exit
BBOT: Goodbye! Have a great day!
```

## Project Structure

- **chatbot.py**: Main chatbot implementation with NLP pipeline and conversation loop
- **data_generator.py**: Intent definitions and response templates

### Intent Categories

The chatbot recognizes the following intent categories:

| Intent | Keywords | Example |
|--------|----------|---------|
| greetings | hello, hi, hey, greetings, etc. | "Hi there" |
| farewells | bye, goodbye, farewell, exit, etc. | "See you later" |
| affection | love, like, adore, heart, etc. | "I love this" |
| compliments | good, great, awesome, excellent, etc. | "You're awesome" |
| identity | who, name, bot, AI, etc. | "Who are you?" |
| jokes | joke, laugh, funny, humor, etc. | "Tell me a joke" |
| And 30+ more categories... | | |

## How It Works

1. **Text Preprocessing**: User input is tokenized, converted to lowercase, and stemmed
2. **Vectorization**: The preprocessed input is converted to a TF-IDF vector
3. **Similarity Matching**: Cosine similarity is calculated between the input vector and all pattern vectors
4. **Intent Selection**: The intent with the highest similarity score is selected
5. **Response Generation**: A random response from the matched intent is returned to the user

## Customization

### Adding New Intents

Edit `data_generator.py` and add a new entry to the `intents` dictionary:

```python
"my_intent": {
    "keywords": ['keyword1', 'keyword2', 'keyword3'],
    "responses": [
        "Response 1",
        "Response 2",
        "Response 3"
    ]
}
```

### Adjusting Similarity Threshold

Modify the threshold value in `chatbot.py` (currently 0.1):

```python
if similarities[0, best_match_index] > 0.1:  # Increase for stricter matching
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

Copyright (c) 2026 Eswaran Tirupathi

## Contributing

Contributions are welcome! Feel free to:
- Add new intents and responses
- Improve the NLP preprocessing
- Optimize the matching algorithm
- Report bugs and suggest features

## Disclaimer

This is an educational project created for learning purposes. It provides basic conversational abilities and is not intended to replace professional chatbot systems.

## Author

Created as part of the IIP 2026 – AIoT & Cybersecurity Development program

## Support

For issues, questions, or suggestions, please open an issue on the repository.

---

**Happy chatting with BBOT!** 🤖
