"""
Example usage script for the Spam Email Detector.
This demonstrates how to use the SpamEmailDetector class for various tasks.
"""

from spam_detector import SpamEmailDetector
from sklearn.model_selection import train_test_split
import os


def example_1_full_pipeline():
    """
    Example 1: Complete training pipeline from scratch
    """
    print("=" * 70)
    print("EXAMPLE 1: Full Training Pipeline")
    print("=" * 70)

    # Check if data file exists
    if not os.path.exists('spam.csv'):
        print("Error: spam.csv not found!")
        print("Please download the SMS Spam Collection dataset first.")
        return

    # Initialize detector
    detector = SpamEmailDetector(max_words=5000, max_len=200)

    # Load and preprocess data
    df = detector.load_data('spam.csv')
    df = detector.preprocess_data(df)

    # Prepare sequences
    X = detector.prepare_sequences(df['cleaned_text'].values)
    y = df['label'].values

    # Split data: 70% train, 15% validation, 15% test
    X_train, X_temp, y_train, y_temp = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )
    X_val, X_test, y_val, y_test = train_test_split(
        X_temp, y_temp, test_size=0.5, random_state=42, stratify=y_temp
    )

    # Build and train model
    detector.build_model()
    history = detector.train(X_train, y_train, X_val, y_val, epochs=20, batch_size=32)

    # Evaluate
    y_pred, y_pred_proba = detector.evaluate(X_test, y_test)

    # Visualizations
    detector.plot_training_history(history)
    detector.plot_confusion_matrix(y_test, y_pred)
    detector.generate_wordcloud(df)

    # Save model
    detector.save_model('spam_detector_model.h5')

    print("\nModel training completed successfully!")


def example_2_load_and_predict():
    """
    Example 2: Load a pre-trained model and make predictions
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Load Model and Make Predictions")
    print("=" * 70)

    # Check if model exists
    if not os.path.exists('spam_detector_model.h5'):
        print("Error: spam_detector_model.h5 not found!")
        print("Please train a model first (run example_1_full_pipeline)")
        return

    # Initialize detector
    detector = SpamEmailDetector(max_words=5000, max_len=200)

    # Load the data to fit the tokenizer
    if os.path.exists('spam.csv'):
        df = detector.load_data('spam.csv')
        df = detector.preprocess_data(df)
        detector.prepare_sequences(df['cleaned_text'].values)

    # Load the trained model
    detector.load_model('spam_detector_model.h5')

    # Test emails
    test_emails = [
        "Congratulations! You've won a $1000 Walmart gift card. Click here to claim now!",
        "Hi John, can we reschedule our meeting to next Tuesday at 2pm?",
        "URGENT: Your account will be suspended. Verify your identity immediately by clicking this link!",
        "Thanks for sending the quarterly report. I'll review it this afternoon.",
        "You have been selected for a FREE cruise to the Bahamas! Call now!",
        "Mom, I'll be home late tonight. Don't wait up.",
        "WINNER WINNER! Claim your prize now before it expires!!!",
        "The project deadline has been extended to next Friday."
    ]

    print("\nTesting predictions on sample emails:\n")

    for i, email in enumerate(test_emails, 1):
        label, confidence = detector.predict(email)

        # Color coding for terminal output
        if label == 'SPAM':
            status = f"[SPAM] - {confidence:.2%} confident"
        else:
            status = f"[HAM]  - {(1-confidence):.2%} confident"

        print(f"\n{i}. Email: {email[:70]}...")
        print(f"   Prediction: {status}")


def example_3_custom_parameters():
    """
    Example 3: Train with custom parameters
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Training with Custom Parameters")
    print("=" * 70)

    if not os.path.exists('spam.csv'):
        print("Error: spam.csv not found!")
        return

    # Initialize with custom parameters
    detector = SpamEmailDetector(
        max_words=10000,  # Larger vocabulary
        max_len=300        # Longer sequences
    )

    # Load and preprocess
    df = detector.load_data('spam.csv')
    df = detector.preprocess_data(df)

    # Prepare sequences
    X = detector.prepare_sequences(df['cleaned_text'].values)
    y = df['label'].values

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Build and train with custom parameters
    detector.build_model()
    history = detector.train(
        X_train, y_train, X_test, y_test,
        epochs=30,      # More epochs
        batch_size=64   # Larger batch size
    )

    # Evaluate
    detector.evaluate(X_test, y_test)

    # Save with custom name
    detector.save_model('spam_detector_custom.h5')

    print("\nCustom model training completed!")


def example_4_batch_prediction():
    """
    Example 4: Predict multiple emails at once
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Batch Prediction")
    print("=" * 70)

    if not os.path.exists('spam_detector_model.h5'):
        print("Error: Model not found!")
        return

    # Initialize and load
    detector = SpamEmailDetector(max_words=5000, max_len=200)

    if os.path.exists('spam.csv'):
        df = detector.load_data('spam.csv')
        df = detector.preprocess_data(df)
        detector.prepare_sequences(df['cleaned_text'].values)

    detector.load_model('spam_detector_model.h5')

    # Batch of emails
    emails = [
        "Win a free iPhone now!",
        "Meeting scheduled for tomorrow",
        "Your account needs verification",
        "Dinner at 7pm?",
        "Claim your lottery winnings!"
    ]

    print("\nBatch predictions:")
    spam_count = 0
    ham_count = 0

    for email in emails:
        label, confidence = detector.predict(email)
        if label == 'SPAM':
            spam_count += 1
        else:
            ham_count += 1

        print(f"  {label}: {email} ({confidence:.2%})")

    print(f"\nSummary: {spam_count} spam, {ham_count} ham")


def example_5_analyze_dataset():
    """
    Example 5: Analyze dataset without training
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 5: Dataset Analysis")
    print("=" * 70)

    if not os.path.exists('spam.csv'):
        print("Error: spam.csv not found!")
        return

    # Initialize detector
    detector = SpamEmailDetector()

    # Load and preprocess
    df = detector.load_data('spam.csv')
    df = detector.preprocess_data(df)

    # Statistics
    print(f"\nDataset Statistics:")
    print(f"  Total emails: {len(df)}")
    print(f"  Spam emails: {df['label'].sum()} ({df['label'].sum()/len(df)*100:.1f}%)")
    print(f"  Ham emails: {len(df) - df['label'].sum()} ({(len(df) - df['label'].sum())/len(df)*100:.1f}%)")

    # Average lengths
    df['text_length'] = df['text'].str.len()
    df['word_count'] = df['text'].str.split().str.len()

    print(f"\nAverage Text Length:")
    print(f"  Spam: {df[df['label']==1]['text_length'].mean():.1f} characters")
    print(f"  Ham: {df[df['label']==0]['text_length'].mean():.1f} characters")

    print(f"\nAverage Word Count:")
    print(f"  Spam: {df[df['label']==1]['word_count'].mean():.1f} words")
    print(f"  Ham: {df[df['label']==0]['word_count'].mean():.1f} words")

    # Generate word clouds
    detector.generate_wordcloud(df)

    print("\nWord clouds generated!")


if __name__ == "__main__":
    """
    Run different examples.
    Comment/uncomment the examples you want to run.
    """

    # Run Example 1: Full training pipeline
    # Uncomment to train a new model from scratch
    # example_1_full_pipeline()

    # Run Example 2: Load model and predict
    # Uncomment to test with a pre-trained model
    # example_2_load_and_predict()

    # Run Example 3: Custom parameters
    # Uncomment to train with custom settings
    # example_3_custom_parameters()

    # Run Example 4: Batch prediction
    # Uncomment to predict multiple emails
    # example_4_batch_prediction()

    # Run Example 5: Dataset analysis
    # Uncomment to analyze the dataset
    # example_5_analyze_dataset()

    print("\n" + "=" * 70)
    print("USAGE INSTRUCTIONS")
    print("=" * 70)
    print("\nUncomment the examples you want to run in the main section.")
    print("\nAvailable examples:")
    print("  1. example_1_full_pipeline()    - Train a new model from scratch")
    print("  2. example_2_load_and_predict()  - Load and use pre-trained model")
    print("  3. example_3_custom_parameters() - Train with custom settings")
    print("  4. example_4_batch_prediction()  - Predict multiple emails")
    print("  5. example_5_analyze_dataset()   - Analyze dataset statistics")
    print("\nEdit this file and uncomment the example(s) you want to run.")
    print("=" * 70)
