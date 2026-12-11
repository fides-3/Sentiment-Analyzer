
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def sentiment_analyzer(text_to_analyze):

    # Create a sentiment analyzer
    analyzer = SentimentIntensityAnalyzer()

    # Analyze the text
    scores = analyzer.polarity_scores(text_to_analyze)

    # Extract the compound score
    score = scores['compound']

    # Determine the sentiment label
    if score >= 0.05:
        label = 'SENT_POSITIVE'
    elif score <= -0.05:
        label = 'SENT_NEGATIVE'
    else:
        label = 'SENT_NEUTRAL'

    # Return the sentiment label and score
    return {'label': label, 'score': score}
