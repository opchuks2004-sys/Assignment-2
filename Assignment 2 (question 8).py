def analyze_text_sentiment(text):

    positive_words = {
        "good", "great", "happy", "excellent", "love",
        "awesome", "best", "wonderful", "success", "joy"
    }

    negative_words = {
        "bad", "hate", "sad", "poor", "terrible",
        "awful", "pain", "angry", "problem", "failure"
    }

    words = text.lower().split()

    positive_count = 0
    negative_count = 0

    vowels = 0
    consonants = 0

    vowel_run = False

    current_run = 0

    for word in words:

        clean_word = ""

        for letter in word:

            if letter.isalpha():
                clean_word += letter

        if clean_word in positive_words:
            positive_count += 1

        elif clean_word in negative_words:
            negative_count += 1

    for letter in text.lower():

        if letter.isalpha():

            if letter in "aeiou":

                vowels += 1
                current_run += 1

                if current_run >= 3:
                    vowel_run = True

            else:

                consonants += 1
                current_run = 0

    score = positive_count - negative_count

    print("\nTEXT ANALYSIS")
    print("-" * 40)
    print("Positive Words :", positive_count)
    print("Negative Words :", negative_count)
    print("Vowels :", vowels)
    print("Consonants :", consonants)
    print("Sentiment Score :", score)

    if vowel_run:
        print("Vowel Run : Yes")

    else:
        print("Vowel Run : No")

    return score


def compare_texts(text1, text2):

    score1 = analyze_text_sentiment(text1)
    score2 = analyze_text_sentiment(text2)

    print("\nCOMPARISON")
    print("-" * 40)

    if score1 > score2:
        print("Text 1 is more positive.")

    elif score2 > score1:
        print("Text 2 is more positive.")

    else:
        print("Both texts have the same sentiment.")


song = "I love the good life because happiness brings joy and wonderful memories."

quote = "Great things never come from comfort zones but success comes through hard work."

complaint = "This service is bad and terrible. I hate the poor customer care."

print("Favourite Song")
analyze_text_sentiment(song)

print("\nMotivational Quote")
analyze_text_sentiment(quote)

print("\nComplaint Message")
analyze_text_sentiment(complaint)

print("\nComparing Song and Complaint")
compare_texts(song, complaint)