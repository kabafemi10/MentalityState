from flask import Flask, render_template, request
from data.questions import QUESTIONS
from utils.ai_analysis import generate_analysis

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/questionnaire")
def questionnaire():
    return render_template("questionnaire.html", questions=QUESTIONS)


@app.route("/resultats", methods=["POST"])
def resultats():

    scores = {
        "stress": [],
        "anxiety": [],
        "mood": [],
        "sleep": [],
        "motivation": [],
        "social": []
    }

    total_values = []

    for q in QUESTIONS:
        value = request.form.get(f"q{q['id']}")
        if value is None:
            continue

        value = int(value)

        # inversion si question positive
        if q["positive"]:
            value = 2 - value

        category = q["category"]

        if category in scores:
            scores[category].append(value)

        total_values.append(value)

    # 📊 score par catégorie
    result = {}
    for cat, values in scores.items():
        if len(values) > 0:
            result[cat] = round((sum(values) / (len(values) * 2)) * 100, 1)
        else:
            result[cat] = 0

    # 🌍 score global
    global_score = round((sum(total_values) / (len(total_values) * 2)) * 100, 1)

    if global_score < 40:
        global_state = "⚠️ Difficultés importantes"
    elif global_score < 70:
        global_state = "🙂 État modéré"
    else:
        global_state = "😄 État positif"

    # 🧠 IA MENTALITYSTATE (AJOUT IMPORTANT)
    analysis = generate_analysis(result, global_score)

    return render_template(
        "result.html",
        result=result,
        global_score=global_score,
        global_state=global_state,
        analysis=analysis
    )


if __name__ == "__main__":
    app.run(debug=True)