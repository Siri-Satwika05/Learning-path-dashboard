import matplotlib.pyplot as plt

# Sample quiz data (you can fetch this from your database)
quiz_data = [
    {"topic": "Variables", "score": 8, "total": 10},
    {"topic": "Control Flow", "score": 7, "total": 10},
    {"topic": "Functions", "score": 6, "total": 10},
    {"topic": "OOP", "score": 9, "total": 10},
    {"topic": "Modules", "score": 10, "total": 10}
]

def calculate_progress(data):
    total_score = sum(item['score'] for item in data)
    total_possible = sum(item['total'] for item in data)
    percentage = (total_score / total_possible) * 100
    return percentage

def text_progress_bar(percentage, length=50):
    filled = int(length * percentage // 100)
    bar = '█' * filled + '-' * (length - filled)
    return f"|{bar}| {percentage:.2f}%"

def plot_topic_scores(data):
    topics = [item['topic'] for item in data]
    scores = [item['score'] for item in data]
    totals = [item['total'] for item in data]

    plt.figure(figsize=(8, 4))
    plt.bar(topics, scores, color='skyblue', label='Score')
    plt.plot(topics, totals, 'ro-', label='Total')
    plt.title("Quiz Performance by Topic")
    plt.xlabel("Topics")
    plt.ylabel("Score")
    plt.legend()
    plt.tight_layout()
    plt.show()

# Display text progress
overall_percentage = calculate_progress(quiz_data)
print("Your Learning Progress:")
print(text_progress_bar(overall_percentage))

# Show visual bar chart
plot_topic_scores(quiz_data)
