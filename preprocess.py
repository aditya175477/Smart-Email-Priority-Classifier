
import re
import string

def clean_email(text):
    """
    Clean email text for machine learning.
    """

    # Convert text into lowercase
    text = text.lower()

    # Remove email URLs
    text = re.sub(r'http\S+|www\S+', '', text)

    # Remove email addresses
    text = re.sub(r'\S+@\S+', '', text)

    # Remove numbers
    text = re.sub(r'\d+', '', text)

    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text


# Test the preprocessing function
if __name__ == "__main__":

    sample_email = "URGENT! Your project meeting is tomorrow at 10 AM."

    cleaned_email = clean_email(sample_email)

    print("Original Email:")
    print(sample_email)

    print("\nCleaned Email:")
    print(cleaned_email)
