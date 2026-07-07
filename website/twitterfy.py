import os
import re
import base64
from io import BytesIO

import tweepy as tw
import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob

# Ajeita o erro do Main.thread in loop
plt.switch_backend("agg")


def get_twitter_api():
    api_key = os.getenv("TWITTER_API_KEY")
    api_secret = os.getenv("TWITTER_API_SECRET")
    access_token = os.getenv("TWITTER_ACCESS_TOKEN")
    access_token_secret = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")

    if not all([api_key, api_secret, access_token, access_token_secret]):
        raise RuntimeError(
            "Credenciais do Twitter não configuradas. Defina TWITTER_API_KEY, TWITTER_API_SECRET, TWITTER_ACCESS_TOKEN e TWITTER_ACCESS_TOKEN_SECRET."
        )

    auth = tw.OAuthHandler(api_key, api_secret)
    auth.set_access_token(access_token, access_token_secret)
    return tw.API(auth, wait_on_rate_limit=True)


try:
    api = get_twitter_api()
except RuntimeError:
    api = None

neg = 0
pos = 0
neu = 0


def search_twitter(palavrachave):
    if palavrachave == "":
        return "Nenhuma palavra selecionada"

    try:
        return graph_draw_circle(analise_sentimento(palavrachave))
    except Exception as exc:
        return f"Erro ao processar a análise no Twitter: {exc}"


def analise_sentimento(palavrachave):
    if api is None:
        raise RuntimeError("API do Twitter não disponível")

    n_search = 100

    query_search = palavrachave + " -filter:retweets"
    cursor_tweets = tw.Cursor(api.search, q=query_search, tweet_mode="extended").items(
        n_search
    )

    all_tweets = [tweet.full_text for tweet in cursor_tweets]

    df = pd.DataFrame(all_tweets, columns=["Tweets"])

    # PREPROCESSING
    # Create a function to clean the tweets
    def clean_txt(text):
        text = re.sub(r"@[A-Za-z0-9]+", "", text)
        text = re.sub(r"#", "", text)
        text = re.sub(r"RT[\s]+", "", text)
        text = re.sub(r"https?:\/\/\S+", "", text)
        return text

    df["Cleaned_Tweets"] = df["Tweets"].apply(clean_txt)

    # FEATURE EXTRACTION AND SELECTION
    # get subjectivity and polarity of tweets
    def get_sub(t):
        return TextBlob(t).sentiment.subjectivity

    def get_pol(t):
        return TextBlob(t).sentiment.polarity

    df["Subjectivity"] = df["Cleaned_Tweets"].apply(get_sub)
    df["Polarity"] = df["Cleaned_Tweets"].apply(get_pol)

    # CLASSIFICATION
    # extract sentiment text
    def get_analise(score):
        if score < 0:
            global neg
            neg += 1
            return "Negative"
        elif score == 0:
            global neu
            neu += 1
            return "Neutro"
        else:
            global pos
            pos += 1
            return "Positivo"

    df["Sentiment"] = df["Polarity"].apply(get_analise)

    # plotting pie chart
    negativo = neg / n_search * 100
    positivo = pos / n_search * 100
    neutro = neu / n_search * 100

    # Zera os valores após uso
    def clear_vars():
        global pos
        pos = 0
        global neg
        neg = 0
        global neu
        neu = 0

    clear_vars()

    # Verifica se zerou
    print(str(pos) + " " + str(neg) + " " + str(neu))

    return [positivo, negativo, neutro]


def graph_draw_circle(analise_sentimento):

    print(analise_sentimento)
    positivo = analise_sentimento[0]
    negativo = analise_sentimento[1]
    neutro = analise_sentimento[2]
    total = positivo + negativo + neutro

    labels = [
        "Positivo [" + str(round(positivo * 100 / total)) + "%" + "]",
        "Neutro [" + str(round(neutro * 100 / total)) + "%" + "]",
        "Negativo [" + str(round(negativo * 100 / total)) + "%" + "]",
    ]
    sizes = [positivo, neutro, negativo]
    explode = (0.1, 0, 0)
    patches, texts = plt.pie(
        sizes, explode=explode, labels=labels, shadow=True, startangle=90
    )
    plt.legend(labels, loc="lower left")
    plt.title("Análise de Sentimento - Bom / Ruim")
    plt.axis("equal")

    # Isso aqui converter o plt para um png, que é convertido em base64 e mandado para a página
    tmpfile = BytesIO()
    plt.savefig(tmpfile, format="png")
    plt.clf()
    plt.close()
    encoded = base64.b64encode(tmpfile.getvalue()).decode("utf-8")

    return format(encoded)


def test(a):
    return a
