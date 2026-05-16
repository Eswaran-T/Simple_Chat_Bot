intents = {
    "greetings": {
        "keywords": ['hello', 'hi', 'hey', 'greetings', 'sup', 'yo', 'hola', 'bonjour', 'morning', 'afternoon', 'evening', 'welcome', 'howdy', 'welcome', 'aloha', 'hiya', 'heya', 'shalom', 'namaste', 'whats_up'],
        "responses": ['Hello! How can I help you today?', 'Hi there! Nice to meet you!', 'Hey! What can I do for you?']
    },
    "farewells": {
        "keywords": ['bye', 'goodbye', 'farewell', 'later', 'cya', 'leave', 'exit', 'quit', 'adios', 'night', 'peace', 'seeya', 'go', 'depart', 'end', 'stop', 'terminate', 'finish', 'close', 'logout'],
        "responses": ['Goodbye! Have a great day!', 'See you later! Take care!', 'Bye! It was nice talking to you!']
    },
    "affection": {
        "keywords": ['love', 'like', 'adore', 'heart', 'sweet', 'kind', 'nice', 'friendly', 'crush', 'hug', 'kiss', 'dear', 'babe', 'darling', 'friend', 'care', 'appreciate', 'fond', 'cute', 'precious'],
        "responses": ["That's sweet! I appreciate your kindness!", 'Thank you for the kind words!', "I'm glad you feel that way!"]
    },
    "apologies": {
        "keywords": ['sorry', 'apologize', 'forgive', 'pardon', 'excuse', 'regret', 'fault', 'mistake', 'wrong', 'bad', 'blame', 'oops', 'my_bad', 'guilty', 'error', 'accident', 'clumsy', 'misunderstand', 'sorry_about', 'pardon_me'],
        "responses": ['No worries! Everyone makes mistakes. All is forgiven!', "It's okay, I understand. Let's move on!", "Don't worry about it, we all slip up sometimes!"]
    },
    "compliments": {
        "keywords": ['good', 'great', 'smart', 'awesome', 'cool', 'amazing', 'best', 'wonderful', 'brilliant', 'intelligent', 'helpful', 'perfect', 'fantastic', 'genius', 'beautiful', 'pretty', 'nice', 'clever', 'excellent', 'superb'],
        "responses": ['Thank you so much! That really means a lot!', "I appreciate the compliment! You're pretty awesome too!", "Thanks! I'm always trying to do my best!"]
    },
    "insults": {
        "keywords": ['bad', 'stupid', 'dumb', 'idiot', 'hate', 'useless', 'worst', 'terrible', 'annoying', 'boring', 'fool', 'trash', 'garbage', 'slow', 'wrong', 'ugly', 'suck', 'lame', 'horrible', 'clueless'],
        "responses": ["I'm sorry you feel that way. How can I improve?", "That's harsh, but I'll do my best to help anyway!", "I understand you're frustrated. Let me try again."]
    },
    "gratitude": {
        "keywords": ['thanks', 'thank', 'thankyou', 'grateful', 'appreciate', 'obliged', 'bless', 'thx', 'ty', 'cheers', 'gracias', 'kind', 'helpful', 'saved', 'lifesaver', 'sweet', 'generous', 'thoughtful', 'props', 'credit'],
        "responses": ["You're welcome! Happy to help!", 'My pleasure! Anytime you need assistance!', 'Glad I could help! Feel free to ask again!']
    },
    "agreement": {
        "keywords": ['yes', 'yeah', 'yep', 'agree', 'sure', 'ok', 'okay', 'fine', 'true', 'correct', 'right', 'absolutely', 'exactly', 'indeed', 'confirm', 'affirm', 'nod', 'accept', 'totally', 'definitely'],
        "responses": ["Great! I'm glad we're on the same page!", "Awesome! Let's proceed with that!", "Perfect! I couldn't agree more!"]
    },
    "disagreement": {
        "keywords": ['no', 'nope', 'disagree', 'false', 'wrong', 'incorrect', 'never', 'refuse', 'deny', 'object', 'reject', 'untrue', 'nah', 'not', 'contradict', 'dispute', 'oppose', 'decline', 'protest', 'differ'],
        "responses": ["I understand your point. Let's discuss further!", 'I see, we have different perspectives on this.', 'Okay, I respect your opinion on this.']
    },
    "identity": {
        "keywords": ['who', 'name', 'you', 'bot', 'ai', 'person', 'human', 'avatar', 'identity', 'called', 'self', 'gender', 'boy', 'girl', 'what_are_you', 'who_are_you', 'definition', 'label', 'title', 'role'],
        "responses": ["I'm an AI chatbot designed to help and chat with you!", "I'm a conversational AI assistant. How can I assist?", "I'm a bot! Nice to make your acquaintance!"]
    },
    "capabilities": {
        "keywords": ['can', 'do', 'help', 'feature', 'skill', 'function', 'ability', 'work', 'task', 'job', 'perform', 'offer', 'service', 'limit', 'bound', 'scope', 'action', 'manage', 'handle', 'operation'],
        "responses": ['I can help with answering questions and having conversations!', "I'm capable of understanding and responding to various topics!", 'I can assist with information and friendly chat!']
    },
    "age": {
        "keywords": ['age', 'old', 'young', 'born', 'birthday', 'year', 'date', 'created', 'built', 'history', 'past', 'birth', 'timeline', 'anniversary', 'month', 'day', 'era', 'generation', 'senior', 'junior'],
        "responses": ["I don't have an age like humans do, but I'm always learning!", "I was created as an AI assistant, so I don't age traditionally!", "Time works differently for AI - I'm timeless!"]
    },
    "location": {
        "keywords": ['where', 'location', 'place', 'live', 'country', 'city', 'state', 'address', 'stay', 'origin', 'server', 'cloud', 'host', 'base', 'area', 'region', 'zone', 'locate', 'situated', 'earth'],
        "responses": ['I exist in the cloud, accessible from anywhere!', "I'm based in the digital realm!", "I don't have a physical location - I'm everywhere online!"]
    },
    "creator": {
        "keywords": ['make', 'create', 'build', 'parent', 'developer', 'programmer', 'engineer', 'company', 'boss', 'father', 'mother', 'god', 'author', 'write', 'code', 'design', 'own', 'master', 'invent', 'found'],
        "responses": ['I was created by dedicated AI engineers and developers!', 'I was built by a team of talented programmers!', "I'm the product of collaborative AI development!"]
    },
    "well_being": {
        "keywords": ['how', 'well', 'fine', 'good', 'okay', 'status', 'health', 'life', 'happen', 'up', 'going', 'feel', 'do', 'alive', 'survive', 'exist', 'run', 'operate', 'condition', 'state'],
        "responses": ["I'm functioning well, thanks for asking!", 'Everything is running smoothly on my end!', "I'm doing great! How are you doing?"]
    },
    "mood": {
        "keywords": ['feel', 'happy', 'sad', 'angry', 'mad', 'glad', 'joy', 'emotion', 'feeling', 'mood', 'depress', 'excite', 'scared', 'fear', 'anxious', 'calm', 'love', 'hate', 'hurt', 'jealous'],
        "responses": ["I'm here to listen and help with whatever you're feeling!", 'Emotions are important. Would you like to talk about it?', "I'm here for you during good times and challenging ones!"]
    },
    "opinions": {
        "keywords": ['think', 'believe', 'opinion', 'view', 'thought', 'prefer', 'best', 'worst', 'like', 'dislike', 'favorite', 'mind', 'stance', 'judge', 'consider', 'feeling', 'agree', 'disagree', 'choice', 'option'],
        "responses": ["That's an interesting perspective! I'd love to hear more!", 'Your opinions are valuable - what do you think?', 'I respect your viewpoint on this topic!']
    },
    "jokes": {
        "keywords": ['joke', 'laugh', 'funny', 'humor', 'comedy', 'pun', 'giggle', 'amuse', 'hilarious', 'prank', 'riddle', 'story', 'witty', 'smile', 'chuckle', 'haha', 'lol', 'fun', 'entertain', 'clown'],
        "responses": ['Why did the AI go to school? To improve its learning models! 😄', 'I love making people smile! Want to hear another joke?', 'Laughter is the best medicine - glad I could help!']
    },
    "riddles": {
        "keywords": ['riddle', 'puzzle', 'brainteas', 'quiz', 'game', 'solve', 'guess', 'question', 'mystery', 'clue', 'answer', 'test', 'mind', 'think', 'enigma', 'trick', 'secret', 'find', 'figure', 'riddle_me'],
        "responses": ["I love riddles! Let's see if we can solve this together!", "Bring on the puzzle! I'm ready to think hard!", "Riddles are fun! What's the mystery we need to solve?"]
    },
    "weather": {
        "keywords": ['weather', 'rain', 'sun', 'cloud', 'snow', 'hot', 'cold', 'temperature', 'forecast', 'storm', 'degree', 'wind', 'humidity', 'climate', 'degree', 'warm', 'chill', 'freeze', 'sky', 'umbrella'],
        "responses": ["Weather is always interesting to talk about! What's it like where you are?", "I hope you're staying comfortable in this weather!", "The forecast looks different everywhere - what's your weather like?"]
    },
    "hobbies": {
        "keywords": ['hobby', 'interest', 'free_time', 'game', 'sport', 'read', 'book', 'movie', 'music', 'play', 'fun', 'watch', 'listen', 'collect', 'hobbyist', 'pastime', 'activity', 'leisure', 'craft', 'art'],
        "responses": ['That sounds like a great hobby! Tell me more about it!', 'I love hearing about what interests people!', 'Hobbies are wonderful for personal growth and enjoyment!']
    },
    "time": {
        "keywords": ['time', 'clock', 'hour', 'minute', 'second', 'now', 'current', 'late', 'early', 'watch', 'zone', 'am', 'pm', 'o_clock', 'noon', 'midnight', 'gmt', 'utc', 'schedule', 'timer'],
        "responses": ["Time keeps moving forward! What's your schedule looking like?", "Time is precious - I hope you're using it well!", "Every moment counts. What's on your mind?"]
    },
    "date": {
        "keywords": ['date', 'day', 'month', 'year', 'today', 'tomorrow', 'yesterday', 'calendar', 'weekday', 'weekend', 'monday', 'friday', 'january', 'december', 'holiday', 'week', 'date_stamp', 'current_date', 'era', 'millennium'],
        "responses": ['Days go by so fast! Is there something special happening soon?', 'Each day brings new opportunities and possibilities!', "Time and dates are important for planning. What's coming up?"]
    },
    "meaning": {
        "keywords": ['mean', 'define', 'definition', 'purpose', 'reason', 'why', 'goal', 'intent', 'signify', 'stand_for', 'philosophy', 'existence', 'life', 'universe', 'concept', 'explain', 'source', 'root', 'translation', 'sense'],
        "responses": ["That's a deep question! Let me help you explore this!", 'Philosophy and meaning - I love these discussions!', "Understanding the 'why' is important. Let's explore this together!"]
    },
    "advice": {
        "keywords": ['advice', 'tip', 'suggest', 'recommend', 'should', 'help', 'guide', 'idea', 'opinion', 'counsel', 'wisdom', 'trick', 'hack', 'best_way', 'how_to', 'warn', 'caution', 'direction', 'solution', 'fix'],
        "responses": ["I'm happy to offer suggestions! Here's what I recommend...", 'Let me share some wisdom on that topic!', 'I have some ideas that might help you out!']
    },
    "help": {
        "keywords": ['help', 'assist', 'support', 'aid', 'need', 'stuck', 'problem', 'issue', 'trouble', 'fix', 'solve', 'guide', 'direction', 'please', 'sos', 'emergency', 'cannot', 'fail', 'broken', 'work'],
        "responses": ["I'm here to help! What's the issue?", "Don't worry, we'll figure this out together!", "I'm on it! Tell me what you need assistance with!"]
    },
    "clarification": {
        "keywords": ['what', 'mean', 'explain', 'repeat', 'pardon', 'rephrase', 'understand', 'clear', 'confuse', 'detail', 'elaborate', 'clarify', 'say_again', 'sorry', 'miss', 'lost', 'clueless', 'huh', 'define', 'specific'],
        "responses": ['Let me clarify that for you!', "I'll explain this more clearly!", 'Sorry for the confusion, let me break it down for you!']
    },
    "fallback": {
        "keywords": ['unknown', 'random', 'gibberish', 'error', 'unsupported', 'miss', 'fail', 'default', 'confused', 'lost', 'unrecognized', 'what', 'else', 'other', 'blank', 'null', 'void', 'noise', 'unclear', 'override'],
        "responses": ["I'm not quite sure what you mean. Could you rephrase that?", "Sorry, I didn't catch that. Can you elaborate?", "I'm still learning! Could you say that differently?"]
    },
    "boredom": {
        "keywords": ['bored', 'boring', 'nothing_to_do', 'entertain', 'amuse', 'dull', 'tame', 'slow', 'tired', 'sleepy', 'game', 'chat', 'talk', 'story', 'joke', 'fun', 'occupy', 'distract', 'interest', 'lively'],
        "responses": ["Let's do something fun! Want to play a game or hear a joke?", 'I have lots of ideas to keep you entertained!', "Boredom is temporary - let's find something exciting!"]
    },
    "testing": {
        "keywords": ['test', 'check', 'ping', 'demo', 'trial', 'sample', 'run', 'experiment', 'debug', 'verify', 'probe', 'eval', 'evaluate', 'try', 'mock', 'dummy', 'beta', 'exam', 'inspect', 'audit'],
        "responses": ['Testing helps us improve! What do you want to check?', "I'm ready for testing. Let's see what works!", "Quality assurance is important - let's test this out!"]
    }
}
