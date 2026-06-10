import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# ---------------- BAR PLOT ----------------
def bar_plot(data, x, y, title):
    plt.figure(figsize=(10,5))
    sns.barplot(x=x, y=y, data=data)
    plt.title(title)
    plt.xticks(rotation=45)
    plt.show()

# ---------------- PLOTLY BAR ----------------
def plotly_bar(data, x, y, title):
    fig = px.bar(data, x=x, y=y, title=title)
    fig.show()

# ---------------- LINE PLOT ----------------
def line_plot(data, x, y, title):
    fig = px.line(data, x=x, y=y, markers=True, title=title)
    fig.show()