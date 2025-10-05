import matplotlib.pyplot as plt
from wordcloud import WordCloud

def requirement_wordcloud(requirements):
    text = " ".join(requirements)
    wc = WordCloud(width=800, height=400, background_color="white").generate(text)
    plt.figure(figsize=(10,5))
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    plt.title("Requirement Keywords WordCloud")
    plt.show()
