import json
import requests
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Assumption: public student-scores API nahi hai, isliye sample data GitHub par host kiya hai.
SCORES_URL = ("https://raw.githubusercontent.com/harshbhongade12/"
              "Accuknox-assignment/main/problem_statement_1/scores.json")


def fetch_scores(url=SCORES_URL):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        print("API fetch failed, local scores.json use kar raha hoon.")
        with open("scores.json", encoding="utf-8") as f:
            return json.load(f)


def calculate_average(students):
    if not students:
        return 0
    return sum(s["score"] for s in students) / len(students)


def create_chart(students, average):
    names = [s["name"] for s in students]
    scores = [s["score"] for s in students]

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(names, scores, color="steelblue")
    ax.axhline(average, color="red", linestyle="--", label=f"Average: {average:.1f}")
    ax.set_ylim(0, 100)
    ax.set_xlabel("Student")
    ax.set_ylabel("Score")
    ax.set_title("Student Test Scores")
    ax.legend()
    return fig


if __name__ == "__main__":
    data = fetch_scores()
    avg = calculate_average(data)
    print(f"Average score: {avg:.2f}")
    create_chart(data, avg).savefig("student_chart.png")
    print("Chart saved as student_chart.png")