
from tkinter import *

BACKGROUND = "CadetBlue1"

window = Tk()
window.title("Typing Speed Test")
window.geometry("700x500")
window.config(background=BACKGROUND)

words = ['door', 'message', 'whom', 'professional', 'may', 'bag', 'yourself', 'form', 'off', 'street', 'or', 'goal', 'part', 'society', 'reduce', 'it', 'nearly', 'management', 'beyond', 'black', 'perhaps', 'peace', 'environment', 'southern', 'employee', 'not', 'fail', 'special', 'information', 'whole', 'again', 'number', 'challenge', 'glass', 'probably', 'violence', 'suddenly', 'entire', 'simple', 'pain', 'point', 'source', 'get', 'kill', 'money', 'amount', 'within', 'cover', 'teacher', 'job', 'discover', 'parent', 'which', 'model', 'attack', 'know', 'case', 'better', 'love', 'admit', 'economy', 'campaign', 'risk', 'board', 'policy', 'suggest', 'Democrat', 'year', 'town', 'candidate', 'student', 'prepare', 'such', 'particular', 'strategy', 'race', 'thought', 'leg', 'available', 'actually', 'big', 'finger', 'early', 'nature', 'stand', 'low', 'the', 'condition', 'quickly', 'push', 'few', 'scene', 'friend', 'fall', 'pattern', 'serve', 'yes', 'certainly', 'voice', 'him', 'Mrs', 'affect', 'opportunity', 'game', 'focus', 'right', 'guess', 'young', 'father', 'miss', 'test', 'girl', 'yet', 'reach', 'problem', 'reflect', 'offer', 'despite', 'me', 'feeling', 'always', 'computer', 'tend', 'private', 'night', 'evening', 'card', 'our', 'soldier', 'instead', 'lot', 'executive', 'director', 'alone', 'rich', 'so', 'nation', 'dream', 'relate', 'shot', 'history', 'age', 'spring', 'three', 'letter', 'others', 'common', 'subject', 'world', 'American', 'stage', 'personal', 'rest', 'item', 'its', 'he', 'involve', 'security', 'new', 'choose', 'whether', 'husband', 'bar', 'never', 'investment', 'worker', 'necessary', 'die', 'loss', 'before', 'certain', 'whatever', 'company', 'there', 'reality', 'already', 'majority', 'nice', 'above', 'give', 'character', 'send', 'fact', 'partner', 'open', 'where', 'successful', 'of', 'human', 'charge', 'name', 'study', 'join', 'ball', 'disease', 'analysis', 'safe', 'effort', 'surface', 'toward', 'second', 'rule', 'factor', 'look', 'major', 'for', 'free', 'visit', 'popular', 'treat', 'huge', 'turn', 'television', 'if', 'natural', 'period', 'civil', 'wind', 'what', 'will', 'movement', 'hotel', 'animal', 'bed', "n't", 'minute', 'yeah', 'remember', 'death', 'to', 'authority', 'blue', 'way', 'style', 'save', 'institution', 'as', 'baby', 'thank', 'site', 'land', 'customer', 'small', 'receive', 'key', 'his', 'Republican', 'win', 'member', 'economic', 'rise', 'indicate', 'protect', 'then', 'fund', 'same', 'four', 'eye', 'behind', 'blood', 'marriage', 'mission', 'edge', 'exist', 'theory', 'brother', 'share', 'full', 'seven', 'begin', 'office', 'some', 'month', 'finish', 'trial', 'week', 'leader', 'sell', 'lawyer', 'feel', 'culture', 'sea', 'put', 'conference', 'million', 'contain', 'per', 'face', 'into', 'buy', 'between', 'generation', 'story', 'Mr', 'knowledge', 'budget', 'top', 'chair', 'staff', 'situation', 'least', 'music', 'cause', 'table', 'consider', 'final', 'difficult', 'statement', 'go', 'police', 'democratic', 'paper', 'woman', 'writer', 'doctor', 'east', 'discussion', 'since', 'success', 'dog', 'upon', 'development', 'war', 'option', 'represent', 'weight', 'guy', 'finally', 'including', 'manage', 'vote', 'across', 'speech', 'step', 'say', 'lead', 'deal', 'time', 'heart', 'listen', 'later', 'sound', 'approach', 'yard', 'support', 'mother', 'article', 'perform', 'center', 'five', 'agree', 'could', 'end', 'nor', 'weapon', 'these', 'claim', 'through', 'more', 'air', 'single', 'effect', 'them', 'follow', 'future', 'check', 'administration', 'much', 'matter', 'main', 'phone', 'do', 'sure', 'radio', 'forward', 'debate', 'bad', 'those', 'meet', 'audience', 'cup', 'various', 'research', 'either', 'possible', 'quality', 'you', 'eat', 'old', 'else', 'health', 'recent', 'almost', 'family', 'establish', 'find', 'example', 'boy', 'next', 'should', 'business', 'pay', 'type', 'area', 'apply', 'middle', 'page', 'hard', 'worry', 'often', 'rather', 'responsibility', 'tonight', 'cultural', 'thus', 'son', 'community', 'value', 'have', 'lose', 'well', 'other', 'skill', 'add', 'industry', 'any', 'system', 'determine', 'firm', 'among', 'government', 'international', 'fear', 'we', 'material', 'water', 'science', 'power', 'program', 'career', 'cell', 'data', 'experience', 'piece', 'former', 'keep', 'room', 'score', 'fire', 'stuff', 'level', 'trade', 'move', 'coach', 'mind', 'catch', 'seat', 'floor', 'fine', 'several', 'hope', 'place', 'education', 'write', 'clearly', 'let', 'describe', 'watch', 'include', 'happy', 'beat', 'chance', 'near', 'gun', 'term', 'red', 'away', 'myself', 'see', 'resource', 'difference', 'record', 'word', 'cold', 'from', 'sit', 'life', 'space', 'hour', 'poor', 'use', 'car', 'hospital', 'summer', 'pull', 'somebody', 'president', 'response', 'really', 'region', 'art', 'technology', 'agent', 'born', 'only', 'seek', 'stay', 'someone', 'prevent', 'indeed', 'structure', 'skin', 'expert', 'nothing', 'role', 'color', 'raise', 'show', 'TV', 'unit', 'last', 'ok', 'class', 'question', 'kind', 'with', 'produce', 'specific', 'physical', 'hit', 'would', 'method', 'trouble', 'require', 'both', 'tax', 'out', 'law', 'her', 'arrive', 'different', 'price', 'I', 'patient', 'help', 'positive', 'film', 'speak', 'something', 'man', 'home', 'carry', 'who', 'hang', 'wide', 'beautiful', 'figure', 'himself', 'political', 'fly', 'energy', 'pass', 'however', 'station', 'talk', 'growth', 'cost', 'military', 'food', 'language', 'expect', 'their', 'heavy', 'star', 'hand', 'than', 'arm', 'decide', 'like', 'ground', 'section', 'behavior', 'note', 'newspaper', 'plan', 'decision', 'most', 'very', 'dark', 'ability', 'fight', 'build', 'child', 'teach', 'choice', 'real', 'road', 'they', 'tree', 'although', 'rock', 'window', 'central', 'scientist', 'season', 'another', 'plant', 'according', 'court', 'ten', 'must', 'interesting', 'occur', 'couple', 'base', 'decade', 'traditional', 'official', 'agreement', 'account']
first_word = words[0]
next_words = " ".join(words[1:])
count = 10
correct = 0
wrong = 0
timer = None


def type_on_canvas(event):
    global typing_id,words,first_word,next_words

    print("Key event:", event.keysym, event.char)
    current_text = typing_canvas.itemcget(typing_id, "text")
    print("current text: " + current_text)
    if event.keysym == "space" or event.keysym == "Return":
        word_count(current_text)
        new_text=""
        words = words[1:]
        first_word = words[0]
        next_words = " ".join(words[1:])
        canvas.itemconfig(first, text=first_word)
        bbox = canvas.bbox(first)
        new_x = bbox[2] + 20
        canvas.coords(next,new_x,40)
        canvas.itemconfig(next, text=next_words)

    elif event.keysym == "BackSpace":
        new_text = current_text[:-1]
    else:
        new_text = current_text + event.char

    typing_canvas.itemconfig(typing_id, text=new_text)

def word_count(input_word):
    global correct,wrong,words
    if input_word == words[0]:
        correct += 1
        correct_label.config(text=f"Correct = {correct}")
    else:
        wrong += 1
        wrong_label.config(text=f"Wrong = {wrong}")

    print(f"Correct: {correct}")
    print(f"Wrong: {wrong}")

def reset():
    global correct,wrong,words,count, first_word,next_words,timer
    correct = 0
    wrong = 0
    words = words
    count = 60
    first_word = words[0]
    next_words = " ".join(words[1:])
    timer_label.config(text="60")
    typing_canvas.itemconfig(typing_id,text="")
    correct_label.config(text="Correct = 0")
    wrong_label.config(text="Wrong = 0")
    window.after_cancel(timer)

def count_down():
    global count,timer

    if count >= 0:
        typing_canvas.bind("<Key>", type_on_canvas)
        typing_canvas.bind("<Button-1>", lambda event: typing_canvas.focus_set())
        typing_canvas.focus_set()

        timer_label.config(text=count)
        count -= 1
        timer = window.after(1000, count_down)
    else:
        typing_canvas.unbind("<Key>")
        correct_label.config(text=f"{correct} WPM")



start_reset = Frame(background=BACKGROUND)
start_reset.pack(padx=10,pady=10)
start_button = Button(start_reset,text="Start",command=count_down)
start_button.pack(padx=10,pady=10, side="left")
reset_button = Button(start_reset,text="Reset",command=reset)
reset_button.pack(padx=10,pady=10,side="right")

timer_label = Label(text="60",background=BACKGROUND, font=("Courier",36, "bold"), fg="white")
timer_label.pack(padx=10,pady=10)

canvas = Canvas(width=520, height=100, bg="#9bdeac", highlightthickness=5)
first = canvas.create_text(20, 40, text=first_word + " ", fill="RoyalBlue1",
                   font=("Courier", 26, "bold"), anchor="nw")

bbox = canvas.bbox(first)
x2 = bbox[2]

next = canvas.create_text(x2, 40, text=next_words,
                   fill="white", font=("Courier", 26, "bold"), anchor="nw")
canvas.pack(padx=10,pady=10)

typing_canvas = Canvas(width=250,height=50,bg="white", highlightthickness=5)
typing_id = typing_canvas.create_text(125, 25, text="", font=("Courier", 24, "bold"), fill="grey")
typing_canvas.pack(pady=10, padx=10)

correct_label = Label(text="Correct = 0", font=("Courier", 24, "bold"), fg="grey", background=BACKGROUND)
correct_label.pack(padx=10)
wrong_label = Label(text="Wrong = 0", font=("Courier", 24, "bold"), fg="grey", background=BACKGROUND)
wrong_label.pack(padx=10)


window.mainloop()