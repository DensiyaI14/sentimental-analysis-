import nltk
import re
nltk.download('stopwords') # stop words
nltk.download('wordnet') # vocabulary for lemmatization
nltk.download('vader_lexicon') # Lexicon for VADER model
nltk.download('punkt') # Tokenizer Rules
nltk.download('punkt_tab')
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import re
def preprocess(review):
    # convert review into lowercase form
    review_lower=review.lower()

    # Remove puncuation number
    review_pun_num_removed=re.sub(r"[^a-z\s]","",review_lower)

    # Tokenize the review: convert sentence into words
    review_tokens=word_tokenize(review_pun_num_removed)

    # Remove stop words
    stop_words=stopwords.words('English')
    review_tokens_stopwords_removed=[token for token in review_tokens if token not in stop_words]

    # Lemmatization 
    lemmatizer=WordNetLemmatizer()
    lemmatized_tokens =[lemmatizer.lemmatize(token,pos='n') for token in review_tokens_stopwords_removed]

    # put together all the token as a single string object
    return " " .join(lemmatized_tokens)
if __name__=='__main__':
    review = 'The product was not good and broken!!!'
    print(process_review(review))

