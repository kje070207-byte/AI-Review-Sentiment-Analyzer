"""Team member 3: create a sentiment distribution chart."""
import matplotlib.pyplot as plt

def create_sentiment_chart(results):
    counts = results["sentiment"].value_counts()
    labels = [name for name in ("POSITIVE", "NEGATIVE") if counts.get(name, 0) > 0]
    values = [int(counts[name]) for name in labels]
    if not values:
        return None
    fig, ax = plt.subplots()
    ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
    ax.set_title("Review Sentiment Distribution")
    ax.axis("equal")
    return fig
