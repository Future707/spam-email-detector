"""
Quick Start Script for Spam Email Detector
This script automates the entire process: download dataset -> train model -> test predictions
"""

import os
import sys


def check_dependencies():
    """Check if all required packages are installed."""
    print("Checking dependencies...")

    required_packages = [
        'numpy', 'pandas', 'matplotlib', 'seaborn',
        'nltk', 'wordcloud', 'tensorflow', 'sklearn', 'kagglehub'
    ]

    missing_packages = []

    for package in required_packages:
        try:
            if package == 'sklearn':
                __import__('sklearn')
            else:
                __import__(package)
        except ImportError:
            missing_packages.append(package)

    if missing_packages:
        print(f"\n✗ Missing packages: {', '.join(missing_packages)}")
        print("\nPlease install requirements:")
        print("  pip install -r requirements.txt")
        return False

    print("✓ All dependencies installed!")
    return True


def download_nltk_data():
    """Download required NLTK data."""
    print("\nDownloading NLTK data...")
    import nltk
    try:
        nltk.download('stopwords', quiet=True)
        print("✓ NLTK stopwords downloaded!")
        return True
    except Exception as e:
        print(f"✗ Error downloading NLTK data: {e}")
        return False


def download_dataset():
    """Download the spam dataset."""
    print("\n" + "=" * 70)
    print("STEP 1: DOWNLOADING DATASET")
    print("=" * 70)

    if os.path.exists('spam.csv'):
        print("\n✓ Dataset already exists: spam.csv")
        response = input("Do you want to re-download? (y/n): ").lower().strip()
        if response != 'y':
            return True

    try:
        from download_dataset import download_sms_spam_dataset, prepare_dataset, verify_dataset

        # Download
        dataset_path = download_sms_spam_dataset()
        if dataset_path is None:
            return False

        # Prepare
        if not prepare_dataset(dataset_path):
            return False

        # Verify
        if not verify_dataset():
            return False

        return True

    except Exception as e:
        print(f"\n✗ Error during dataset download: {e}")
        return False


def train_model():
    """Train the spam detection model."""
    print("\n" + "=" * 70)
    print("STEP 2: TRAINING MODEL")
    print("=" * 70)

    try:
        from spam_detector import SpamEmailDetector
        from sklearn.model_selection import train_test_split

        # Initialize
        print("\nInitializing detector...")
        detector = SpamEmailDetector(max_words=5000, max_len=200)

        # Load data
        df = detector.load_data('spam.csv')
        df = detector.preprocess_data(df)

        # Generate visualizations
        print("\nGenerating word clouds...")
        detector.generate_wordcloud(df)

        # Prepare data
        print("\nPreparing sequences...")
        X = detector.prepare_sequences(df['cleaned_text'].values)
        y = df['label'].values

        # Split data
        print("\nSplitting data...")
        X_train, X_temp, y_train, y_temp = train_test_split(
            X, y, test_size=0.3, random_state=42, stratify=y
        )
        X_val, X_test, y_val, y_test = train_test_split(
            X_temp, y_temp, test_size=0.5, random_state=42, stratify=y_temp
        )

        print(f"  Train: {len(X_train)} samples")
        print(f"  Validation: {len(X_val)} samples")
        print(f"  Test: {len(X_test)} samples")

        # Build and train
        detector.build_model()
        history = detector.train(X_train, y_train, X_val, y_val, epochs=20, batch_size=32)

        # Evaluate
        y_pred, _ = detector.evaluate(X_test, y_test)

        # Visualizations
        print("\nGenerating visualizations...")
        detector.plot_training_history(history)
        detector.plot_confusion_matrix(y_test, y_pred)

        # Save model
        detector.save_model('spam_detector_model.h5')

        print("\n✓ Model training completed!")
        return True, detector

    except Exception as e:
        print(f"\n✗ Error during training: {e}")
        import traceback
        traceback.print_exc()
        return False, None


def test_predictions(detector):
    """Test the model with sample emails."""
    print("\n" + "=" * 70)
    print("STEP 3: TESTING PREDICTIONS")
    print("=" * 70)

    test_emails = [
        "Congratulations! You've won a $1000 Walmart gift card. Click here now!",
        "Hi Sarah, can we reschedule our meeting to next Tuesday at 3pm?",
        "URGENT: Your account has been compromised. Verify immediately!",
        "Thanks for the project update. Looks great!",
        "You are the lucky winner! Claim your FREE iPhone now!!!",
        "Mom, I'll be home late tonight. Don't wait for dinner.",
        "Limited time offer! Buy now and get 90% discount!",
        "The quarterly report is ready for your review."
    ]

    print("\nTesting with sample emails:\n")

    spam_count = 0
    ham_count = 0

    for i, email in enumerate(test_emails, 1):
        label, confidence = detector.predict(email)

        if label == 'SPAM':
            spam_count += 1
            emoji = "🚨"
        else:
            ham_count += 1
            emoji = "✓"

        print(f"{i}. {emoji} [{label}] {confidence:.1%}")
        print(f"   {email[:65]}...")
        print()

    print(f"\nResults: {spam_count} spam, {ham_count} ham detected")
    return True


def interactive_mode(detector):
    """Allow user to test their own emails."""
    print("\n" + "=" * 70)
    print("INTERACTIVE MODE")
    print("=" * 70)
    print("\nEnter your own emails to classify (or 'quit' to exit)")
    print("=" * 70)

    while True:
        try:
            email = input("\nEnter email text: ").strip()

            if email.lower() in ['quit', 'exit', 'q']:
                print("\nExiting interactive mode...")
                break

            if not email:
                print("Please enter some text!")
                continue

            label, confidence = detector.predict(email)

            if label == 'SPAM':
                print(f"\n🚨 SPAM DETECTED! (Confidence: {confidence:.1%})")
            else:
                print(f"\n✓ This looks like HAM (Confidence: {(1-confidence):.1%})")

        except KeyboardInterrupt:
            print("\n\nExiting interactive mode...")
            break
        except Exception as e:
            print(f"\nError: {e}")


def main():
    """Main execution flow."""
    print("\n" + "=" * 70)
    print("SPAM EMAIL DETECTOR - QUICK START")
    print("=" * 70)
    print("\nThis script will:")
    print("  1. Download the SMS Spam Collection dataset")
    print("  2. Train a spam detection model")
    print("  3. Test predictions on sample emails")
    print("  4. Allow you to test your own emails")
    print("=" * 70)

    # Check dependencies
    if not check_dependencies():
        sys.exit(1)

    # Download NLTK data
    if not download_nltk_data():
        print("\nWarning: NLTK data download failed. Continuing anyway...")

    # Step 1: Download dataset
    if not download_dataset():
        print("\n✗ Failed to download dataset!")
        print("\nPlease download manually and save as 'spam.csv'")
        sys.exit(1)

    # Step 2: Train model
    success, detector = train_model()
    if not success:
        print("\n✗ Failed to train model!")
        sys.exit(1)

    # Step 3: Test predictions
    test_predictions(detector)

    # Step 4: Interactive mode
    print("\n" + "=" * 70)
    response = input("\nWould you like to try interactive mode? (y/n): ").lower().strip()
    if response == 'y':
        interactive_mode(detector)

    # Final summary
    print("\n" + "=" * 70)
    print("QUICK START COMPLETE!")
    print("=" * 70)
    print("\nGenerated files:")
    print("  ✓ spam.csv - Dataset")
    print("  ✓ spam_detector_model.h5 - Trained model")
    print("  ✓ training_history.png - Training metrics")
    print("  ✓ confusion_matrix.png - Confusion matrix")
    print("  ✓ wordclouds.png - Word cloud visualizations")
    print("\nNext steps:")
    print("  - Review the generated visualizations")
    print("  - Check example_usage.py for more advanced usage")
    print("  - Customize the model in spam_detector.py")
    print("=" * 70)


if __name__ == "__main__":
    main()
