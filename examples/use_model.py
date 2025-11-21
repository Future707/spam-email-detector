"""
Simple script to use the trained spam detector model.
Run this AFTER you have trained the model!
"""

from spam_detector import SpamEmailDetector

def main():
    print("=" * 70)
    print("SPAM DETECTOR - PREDICTION MODE")
    print("=" * 70)

    # Step 1: Initialize the detector
    print("\n[1/4] Initializing detector...")
    detector = SpamEmailDetector(max_words=5000, max_len=200)

    # Step 2: Load the dataset to fit the tokenizer
    # (This is needed because the tokenizer needs to know the vocabulary)
    print("[2/4] Loading dataset to initialize tokenizer...")
    df = detector.load_data('spam.csv')
    df = detector.preprocess_data(df)
    detector.prepare_sequences(df['cleaned_text'].values)

    # Step 3: Load the trained model
    print("[3/4] Loading trained model...")
    detector.load_model('spam_detector_model.h5')

    # Step 4: Make predictions
    print("[4/4] Model ready! Making predictions...\n")
    print("=" * 70)

    # Test with sample emails
    test_emails = [
        "Congratulations! You've won a prize!",
        "Hi, can we meet tomorrow at 3pm?",
        "URGENT: Your account will be suspended!",
        "Thanks for the report, I'll review it soon.",
        "Click here to claim your FREE gift card NOW!!!",
        "Mom, I'll be home late tonight.",
        "You have been selected for a special offer!",
        "The meeting has been rescheduled to Friday."
    ]

    for i, email in enumerate(test_emails, 1):
        label, confidence = detector.predict(email)

        # Format output
        status = "🚨 SPAM" if label == "SPAM" else "✅ HAM"
        conf_percent = confidence if label == "SPAM" else (1 - confidence)

        print(f"\n{i}. {status}")
        print(f"   Email: {email}")
        print(f"   Confidence: {conf_percent:.2%}")

    print("\n" + "=" * 70)
    print("INTERACTIVE MODE")
    print("=" * 70)
    print("\nType your own email to check if it's spam (or 'quit' to exit)\n")

    while True:
        user_input = input("Enter email text: ").strip()

        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\nGoodbye!")
            break

        if not user_input:
            print("Please enter some text!\n")
            continue

        label, confidence = detector.predict(user_input)
        status = "🚨 SPAM" if label == "SPAM" else "✅ HAM"
        conf_percent = confidence if label == "SPAM" else (1 - confidence)

        print(f"→ Prediction: {status} (Confidence: {conf_percent:.2%})\n")


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as e:
        if 'spam_detector_model.h5' in str(e):
            print("\n❌ ERROR: Trained model not found!")
            print("\nYou need to train the model first. Run one of these:")
            print("  1. python spam_detector.py")
            print("  2. python quick_start.py")
            print("\nAfter training completes, run this script again.")
        elif 'spam.csv' in str(e):
            print("\n❌ ERROR: Dataset not found!")
            print("\nDownload the dataset first:")
            print("  python download_dataset.py")
        else:
            raise
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
