from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/result", methods=["POST"])
def result():
    answers = request.form.values()

    # count dictionary
    count = {
        'e': 0, 'i': 0,
        's': 0, 'n': 0,
        't': 0, 'f': 0,
        'j': 0, 'p': 0
    }

    # count letters from answers like "es", "nf"
    for answer in answers:
        for letter in answer:
            count[letter] += 1

    # build MBTI result
    mbti = ""
    mbti += "E" if count['e'] >= count['i'] else "I"
    mbti += "S" if count['s'] >= count['n'] else "N"
    mbti += "T" if count['t'] >= count['f'] else "F"
    mbti += "J" if count['j'] >= count['p'] else "P"

#links to photos of characters
    photo_map = {
        "INTJ": "https://i.pinimg.com/736x/81/9b/43/819b4341450deda7a04b3ca309725c3b.jpg",
        "INFP": "https://i.pinimg.com/736x/0f/09/49/0f094977ef0b42579bcd396c7676fa08.jpg",
        "ENFP": "https://i.pinimg.com/736x/5d/6c/20/5d6c20a96b64f37f21399f1f6d71a8ba.jpg",
        "ISTJ": "https://i.pinimg.com/736x/81/9b/43/819b4341450deda7a04b3ca309725c3b.jpg",
        "ENTP": "https://i.pinimg.com/736x/81/9b/43/819b4341450deda7a04b3ca309725c3b.jpg",
        "ISFP": "https://i.pinimg.com/736x/81/9b/43/819b4341450deda7a04b3ca309725c3b.jpg",
        "ESFJ": "https://i.pinimg.com/736x/81/9b/43/819b4341450deda7a04b3ca309725c3b.jpg",
        "INFJ": "https://i.pinimg.com/736x/81/9b/43/819b4341450deda7a04b3ca309725c3b.jpg"
    }

    # character mapping (NOW inside function ✅)
    character_map = {
        "INTJ": ("Mr. Darcy", "Pride and Prejudice", "Strategic and reserved"),
        "INFP": ("William Wordsworth", "Romantic Poet", "Idealistic and empathetic"),
        "ENFP": ("Samuel Taylor Coleridge", "Kubla Khan", "Creative and enthusiastic"),
        "ISTJ": ("Robinson Crusoe", "Robinson Crusoe", "Practical and responsible"),
        "ENTP": ("Sherlock Holmes", "Arthur Conan Doyle", "Innovative and confident"),
        "ISFP": ("Lucy Pevensie", "The Chronicles of Narnia", "Gentle and artistic"),
        "ESFJ": ("Mrs. Bennet", "Pride and Prejudice", "Social and caring"),
        "INFJ": ("Jane Eyre", "Jane Eyre", "Compassionate and insightful")
    }

    character, work, personality = character_map.get(mbti, ("Unknown Character", "Unknown Work", 
                                                            "Unknown Personality"))

    photo_url = photo_map.get(mbti, 'Unknown Photo URL')

    return render_template(
        "result.html",
        result=mbti,
        character=character,
        work=work,
        personality=personality,
        photo_url=photo_url
    )


if __name__ == '__main__':
    app.run(debug=True)