# API Documentation

Complete API reference for the Spam Email Detector.

## Table of Contents

- [SpamEmailDetector Class](#spamemaildetector-class)
- [Methods](#methods)
- [Examples](#examples)

## SpamEmailDetector Class

The main class for spam detection functionality.

### Constructor

```python
SpamEmailDetector(max_words=5000, max_len=200)
```

**Parameters:**

- `max_words` (int, optional): Maximum number of words to keep in vocabulary. Default: 5000
- `max_len` (int, optional): Maximum length of text sequences. Default: 200

**Returns:** SpamEmailDetector instance

**Example:**

```python
detector = SpamEmailDetector(max_words=10000, max_len=300)
```

## Methods

### load_data()

Load email dataset from CSV file.

```python
load_data(file_path)
```

**Parameters:**

- `file_path` (str): Path to the CSV file

**Returns:** pandas.DataFrame

**Supported Formats:**

- Columns: `['v1', 'v2']` → Converted to `['label', 'text']`
- Columns: `['Category', 'Message']` → Converted to `['label', 'text']`
- Columns: `['sms', 'label']` → Converted to `['text', 'label']`

**Example:**

```python
df = detector.load_data('spam.csv')
```

### preprocess_data()

Clean and preprocess the dataset.

```python
preprocess_data(df)
```

**Parameters:**

- `df` (pandas.DataFrame): Input dataframe with 'text' and 'label' columns

**Returns:** pandas.DataFrame with added 'cleaned_text' column

**Preprocessing Steps:**

1. Lowercase conversion
2. Punctuation removal
3. Number removal
4. Stopwords removal

**Example:**

```python
df = detector.preprocess_data(df)
```

### prepare_sequences()

Convert text to sequences of integers.

```python
prepare_sequences(texts)
```

**Parameters:**

- `texts` (array-like): List of text strings

**Returns:** numpy.ndarray of padded sequences

**Example:**

```python
X = detector.prepare_sequences(df['cleaned_text'].values)
```

### build_model()

Build the LSTM neural network model.

```python
build_model()
```

**Returns:** keras.Model

**Architecture:**

- Embedding Layer (128 dimensions)
- Bidirectional LSTM (64 units)
- Dropout (0.5)
- Global Max Pooling
- Dense (64 units, ReLU)
- Dropout (0.5)
- Dense (32 units, ReLU)
- Dropout (0.3)
- Output Dense (1 unit, Sigmoid)

**Compilation:**

- Optimizer: Adam
- Loss: Binary Crossentropy
- Metrics: Accuracy, Precision, Recall

**Example:**

```python
model = detector.build_model()
```

### train()

Train the model.

```python
train(X_train, y_train, X_val, y_val, epochs=20, batch_size=32)
```

**Parameters:**

- `X_train` (numpy.ndarray): Training sequences
- `y_train` (numpy.ndarray): Training labels
- `X_val` (numpy.ndarray): Validation sequences
- `y_val` (numpy.ndarray): Validation labels
- `epochs` (int, optional): Number of training epochs. Default: 20
- `batch_size` (int, optional): Batch size. Default: 32

**Returns:** keras.callbacks.History

**Callbacks:**

- Early Stopping (patience=3)
- Reduce Learning Rate on Plateau (patience=2)

**Example:**

```python
history = detector.train(X_train, y_train, X_val, y_val, epochs=25, batch_size=64)
```

### evaluate()

Evaluate the model on test data.

```python
evaluate(X_test, y_test)
```

**Parameters:**

- `X_test` (numpy.ndarray): Test sequences
- `y_test` (numpy.ndarray): Test labels

**Returns:** tuple of (predictions, probabilities)

**Prints:**

- Classification report (precision, recall, f1-score)
- Overall accuracy

**Example:**

```python
y_pred, y_pred_proba = detector.evaluate(X_test, y_test)
```

### predict()

Predict if a single email is spam or ham.

```python
predict(text)
```

**Parameters:**

- `text` (str): Email text to classify

**Returns:** tuple of (label, confidence)

- `label` (str): "SPAM" or "HAM"
- `confidence` (float): Confidence score (0.0 to 1.0)

**Example:**

```python
label, confidence = detector.predict("Win a free iPhone!")
print(f"{label} - {confidence:.2%}")
# Output: SPAM - 99.87%
```

### save_model()

Save the trained model to disk.

```python
save_model(model_path='spam_detector_model.h5')
```

**Parameters:**

- `model_path` (str, optional): Path to save the model. Default: 'spam_detector_model.h5'

**Example:**

```python
detector.save_model('my_model.h5')
```

### load_model()

Load a trained model from disk.

```python
load_model(model_path='spam_detector_model.h5')
```

**Parameters:**

- `model_path` (str, optional): Path to the saved model. Default: 'spam_detector_model.h5'

**Example:**

```python
detector.load_model('my_model.h5')
```

### plot_training_history()

Plot training metrics (accuracy, loss, precision, recall).

```python
plot_training_history(history)
```

**Parameters:**

- `history` (keras.callbacks.History): Training history object

**Saves:** `training_history.png`

**Example:**

```python
detector.plot_training_history(history)
```

### plot_confusion_matrix()

Plot confusion matrix.

```python
plot_confusion_matrix(y_test, y_pred)
```

**Parameters:**

- `y_test` (numpy.ndarray): True labels
- `y_pred` (numpy.ndarray): Predicted labels

**Saves:** `confusion_matrix.png`

**Example:**

```python
detector.plot_confusion_matrix(y_test, y_pred)
```

### generate_wordcloud()

Generate word clouds for spam and ham emails.

```python
generate_wordcloud(df)
```

**Parameters:**

- `df` (pandas.DataFrame): Dataframe with 'label' and 'cleaned_text' columns

**Saves:** `wordclouds.png`

**Example:**

```python
detector.generate_wordcloud(df)
```

## Complete Usage Example

```python
from spam_detector import SpamEmailDetector
from sklearn.model_selection import train_test_split

# 1. Initialize
detector = SpamEmailDetector(max_words=5000, max_len=200)

# 2. Load and preprocess data
df = detector.load_data('spam.csv')
df = detector.preprocess_data(df)

# 3. Prepare sequences
X = detector.prepare_sequences(df['cleaned_text'].values)
y = df['label'].values

# 4. Split data
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)
X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.5, random_state=42, stratify=y_temp
)

# 5. Build and train
detector.build_model()
history = detector.train(X_train, y_train, X_val, y_val, epochs=20)

# 6. Evaluate
y_pred, y_pred_proba = detector.evaluate(X_test, y_test)

# 7. Visualizations
detector.plot_training_history(history)
detector.plot_confusion_matrix(y_test, y_pred)
detector.generate_wordcloud(df)

# 8. Save model
detector.save_model('spam_detector_model.h5')

# 9. Make predictions
email = "Congratulations! You won $1000!"
label, confidence = detector.predict(email)
print(f"{label} - {confidence:.2%}")
```

## Error Handling

The class includes error handling for common issues:

- **FileNotFoundError**: Dataset or model file not found
- **ValueError**: Invalid data format or shape
- **KeyError**: Missing required columns in dataset

**Example:**

```python
try:
    df = detector.load_data('spam.csv')
except FileNotFoundError:
    print("Dataset not found. Please download it first.")
```

## Performance Tips

1. **Larger Vocabulary**: Increase `max_words` for better performance on large datasets
2. **Longer Sequences**: Increase `max_len` if your texts are typically longer
3. **Batch Size**: Increase for faster training (requires more RAM)
4. **Epochs**: Increase if model is underfitting (watch for overfitting)

## Version Compatibility

- Python: 3.8+
- TensorFlow: 2.10+
- NumPy: 1.23+
- Pandas: 1.5+

---

For more examples, see the `examples/` directory.
