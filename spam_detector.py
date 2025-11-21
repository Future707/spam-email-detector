import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

import string
import nltk
from nltk.corpus import stopwords
from wordcloud import WordCloud
nltk.download('stopwords')

import tensorflow as tf
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout, Bidirectional, GlobalMaxPooling1D
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from keras.callbacks import EarlyStopping, ReduceLROnPlateau

import warnings
warnings.filterwarnings('ignore')

import os


class SpamEmailDetector:
    """
    A complete spam email detection system using LSTM neural networks.
    """

    def __init__(self, max_words=5000, max_len=200):
        """
        Initialize the spam detector.

        Args:
            max_words: Maximum number of words to keep in vocabulary
            max_len: Maximum length of sequences
        """
        self.max_words = max_words
        self.max_len = max_len
        self.tokenizer = None
        self.model = None
        self.stop_words = set(stopwords.words('english'))

    def load_data(self, file_path):
        """
        Load email dataset from CSV file.
        Expected columns: 'text' or 'message' and 'label' or 'spam'
        """
        print("Loading data...")
        df = pd.read_csv(file_path, encoding='latin-1')

        # Handle different column names
        if 'v1' in df.columns and 'v2' in df.columns:
            df = df[['v1', 'v2']]
            df.columns = ['label', 'text']
        elif 'Category' in df.columns and 'Message' in df.columns:
            df.columns = ['label', 'text']
        elif 'sms' in df.columns and 'label' in df.columns:
            df = df[['label', 'sms']]
            df.columns = ['label', 'text']

        # Convert labels to binary (handle both string and numeric formats)
        if df['label'].dtype == 'object':
            df['label'] = df['label'].map({'ham': 0, 'spam': 1})
        # If already numeric (0/1), keep as is

        print(f"Dataset loaded: {len(df)} emails")
        print(f"Spam emails: {df['label'].sum()}")
        print(f"Ham emails: {len(df) - df['label'].sum()}")

        return df

    def clean_text(self, text):
        """
        Clean and preprocess text data.
        """
        # Convert to lowercase
        text = text.lower()

        # Remove punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))

        # Remove numbers
        text = ''.join([char for char in text if not char.isdigit()])

        # Remove stopwords
        words = text.split()
        words = [word for word in words if word not in self.stop_words]

        return ' '.join(words)

    def preprocess_data(self, df):
        """
        Preprocess the dataset.
        """
        print("Preprocessing data...")

        # Clean text
        df['cleaned_text'] = df['text'].apply(self.clean_text)

        # Remove empty texts
        df = df[df['cleaned_text'].str.len() > 0]

        return df

    def prepare_sequences(self, texts):
        """
        Convert texts to sequences of integers.
        """
        if self.tokenizer is None:
            self.tokenizer = Tokenizer(num_words=self.max_words, oov_token='<OOV>')
            self.tokenizer.fit_on_texts(texts)

        sequences = self.tokenizer.texts_to_sequences(texts)
        padded_sequences = pad_sequences(sequences, maxlen=self.max_len, padding='post', truncating='post')

        return padded_sequences

    def build_model(self):
        """
        Build LSTM model for spam detection.
        """
        print("Building model...")

        self.model = Sequential([
            Embedding(input_dim=self.max_words, output_dim=128, input_length=self.max_len),
            Bidirectional(LSTM(64, return_sequences=True)),
            Dropout(0.5),
            GlobalMaxPooling1D(),
            Dense(64, activation='relu'),
            Dropout(0.5),
            Dense(32, activation='relu'),
            Dropout(0.3),
            Dense(1, activation='sigmoid')
        ])

        self.model.compile(
            optimizer='adam',
            loss='binary_crossentropy',
            metrics=['accuracy', tf.keras.metrics.Precision(), tf.keras.metrics.Recall()]
        )

        print(self.model.summary())

        return self.model

    def train(self, X_train, y_train, X_val, y_val, epochs=20, batch_size=32):
        """
        Train the model.
        """
        print("Training model...")

        # Callbacks
        early_stop = EarlyStopping(monitor='val_loss', patience=3, restore_best_weights=True)
        reduce_lr = ReduceLROnPlateau(monitor='val_loss', factor=0.2, patience=2, min_lr=0.0001)

        history = self.model.fit(
            X_train, y_train,
            validation_data=(X_val, y_val),
            epochs=epochs,
            batch_size=batch_size,
            callbacks=[early_stop, reduce_lr],
            verbose=1
        )

        return history

    def evaluate(self, X_test, y_test):
        """
        Evaluate the model.
        """
        print("\nEvaluating model...")

        # Predictions
        y_pred_proba = self.model.predict(X_test)
        y_pred = (y_pred_proba > 0.5).astype(int).flatten()

        # Metrics
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred, target_names=['Ham', 'Spam']))

        print(f"\nAccuracy: {accuracy_score(y_test, y_pred):.4f}")

        return y_pred, y_pred_proba

    def plot_training_history(self, history):
        """
        Plot training history.
        """
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))

        # Accuracy
        axes[0, 0].plot(history.history['accuracy'], label='Train Accuracy')
        axes[0, 0].plot(history.history['val_accuracy'], label='Val Accuracy')
        axes[0, 0].set_title('Model Accuracy')
        axes[0, 0].set_xlabel('Epoch')
        axes[0, 0].set_ylabel('Accuracy')
        axes[0, 0].legend()
        axes[0, 0].grid(True)

        # Loss
        axes[0, 1].plot(history.history['loss'], label='Train Loss')
        axes[0, 1].plot(history.history['val_loss'], label='Val Loss')
        axes[0, 1].set_title('Model Loss')
        axes[0, 1].set_xlabel('Epoch')
        axes[0, 1].set_ylabel('Loss')
        axes[0, 1].legend()
        axes[0, 1].grid(True)

        # Precision
        axes[1, 0].plot(history.history['precision'], label='Train Precision')
        axes[1, 0].plot(history.history['val_precision'], label='Val Precision')
        axes[1, 0].set_title('Model Precision')
        axes[1, 0].set_xlabel('Epoch')
        axes[1, 0].set_ylabel('Precision')
        axes[1, 0].legend()
        axes[1, 0].grid(True)

        # Recall
        axes[1, 1].plot(history.history['recall'], label='Train Recall')
        axes[1, 1].plot(history.history['val_recall'], label='Val Recall')
        axes[1, 1].set_title('Model Recall')
        axes[1, 1].set_xlabel('Epoch')
        axes[1, 1].set_ylabel('Recall')
        axes[1, 1].legend()
        axes[1, 1].grid(True)

        plt.tight_layout()
        plt.savefig('training_history.png', dpi=300, bbox_inches='tight')
        print("Training history saved to 'training_history.png'")
        plt.show()

    def plot_confusion_matrix(self, y_test, y_pred):
        """
        Plot confusion matrix.
        """
        cm = confusion_matrix(y_test, y_pred)

        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                    xticklabels=['Ham', 'Spam'],
                    yticklabels=['Ham', 'Spam'])
        plt.title('Confusion Matrix')
        plt.ylabel('True Label')
        plt.xlabel('Predicted Label')
        plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
        print("Confusion matrix saved to 'confusion_matrix.png'")
        plt.show()

    def generate_wordcloud(self, df):
        """
        Generate word clouds for spam and ham emails.
        """
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))

        # Spam word cloud
        spam_text = ' '.join(df[df['label'] == 1]['cleaned_text'].values)
        wordcloud_spam = WordCloud(width=800, height=400,
                                   background_color='white',
                                   colormap='Reds').generate(spam_text)

        axes[0].imshow(wordcloud_spam, interpolation='bilinear')
        axes[0].set_title('Spam Emails Word Cloud', fontsize=16)
        axes[0].axis('off')

        # Ham word cloud
        ham_text = ' '.join(df[df['label'] == 0]['cleaned_text'].values)
        wordcloud_ham = WordCloud(width=800, height=400,
                                  background_color='white',
                                  colormap='Greens').generate(ham_text)

        axes[1].imshow(wordcloud_ham, interpolation='bilinear')
        axes[1].set_title('Ham Emails Word Cloud', fontsize=16)
        axes[1].axis('off')

        plt.tight_layout()
        plt.savefig('wordclouds.png', dpi=300, bbox_inches='tight')
        print("Word clouds saved to 'wordclouds.png'")
        plt.show()

    def predict(self, text):
        """
        Predict if a single email is spam or ham.
        """
        cleaned = self.clean_text(text)
        sequence = self.tokenizer.texts_to_sequences([cleaned])
        padded = pad_sequences(sequence, maxlen=self.max_len, padding='post', truncating='post')

        prediction = self.model.predict(padded)[0][0]

        return 'SPAM' if prediction > 0.5 else 'HAM', prediction

    def save_model(self, model_path='spam_detector_model.h5'):
        """
        Save the trained model.
        """
        self.model.save(model_path)
        print(f"Model saved to {model_path}")

    def load_model(self, model_path='spam_detector_model.h5'):
        """
        Load a trained model.
        """
        self.model = tf.keras.models.load_model(model_path)
        print(f"Model loaded from {model_path}")


def main():
    """
    Main function to run the spam detection pipeline.
    """
    # Initialize detector
    detector = SpamEmailDetector(max_words=5000, max_len=200)

    # Load data (you need to provide your own dataset)
    # Common datasets: SMS Spam Collection, Enron Email Dataset
    # Download from: https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset

    print("=" * 60)
    print("SPAM EMAIL DETECTOR WITH TENSORFLOW")
    print("=" * 60)

    # Check if data file exists
    data_file = 'spam.csv'  # Update with your data file path

    if not os.path.exists(data_file):
        print(f"\nError: Data file '{data_file}' not found!")
        print("\nPlease download a spam dataset and save it as 'spam.csv'")
        print("Recommended: SMS Spam Collection Dataset from Kaggle")
        print("URL: https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset")
        return

    # Load and preprocess data
    df = detector.load_data(data_file)
    df = detector.preprocess_data(df)

    # Generate word clouds
    print("\nGenerating word clouds...")
    detector.generate_wordcloud(df)

    # Prepare sequences
    X = detector.prepare_sequences(df['cleaned_text'].values)
    y = df['label'].values

    # Split data
    X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
    X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=0.5, random_state=42, stratify=y_temp)

    print(f"\nTrain set: {len(X_train)} samples")
    print(f"Validation set: {len(X_val)} samples")
    print(f"Test set: {len(X_test)} samples")

    # Build and train model
    detector.build_model()
    history = detector.train(X_train, y_train, X_val, y_val, epochs=20, batch_size=32)

    # Plot training history
    detector.plot_training_history(history)

    # Evaluate model
    y_pred, y_pred_proba = detector.evaluate(X_test, y_test)

    # Plot confusion matrix
    detector.plot_confusion_matrix(y_test, y_pred)

    # Save model
    detector.save_model('spam_detector_model.h5')

    # Test predictions
    print("\n" + "=" * 60)
    print("TESTING PREDICTIONS")
    print("=" * 60)

    test_emails = [
        "Congratulations! You've won a $1000 gift card. Click here to claim now!",
        "Hi, can we schedule a meeting for tomorrow at 3pm?",
        "URGENT: Your account will be suspended. Verify your identity immediately!",
        "Thanks for the document. I'll review it and get back to you."
    ]

    for email in test_emails:
        label, confidence = detector.predict(email)
        print(f"\nEmail: {email[:60]}...")
        print(f"Prediction: {label} (Confidence: {confidence:.4f})")


if __name__ == "__main__":
    main()
