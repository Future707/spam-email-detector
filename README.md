# Spam Email Detector with TensorFlow

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange)
![License](https://img.shields.io/badge/license-MIT-green)
![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)

A deep learning-based spam email detection system using LSTM (Long Short-Term Memory) neural networks with TensorFlow/Keras.

## Features

- **LSTM Neural Network**: Bidirectional LSTM architecture for superior text classification
- **High Accuracy**: Achieves 98%+ accuracy on SMS Spam Collection dataset
- **Easy to Use**: Simple API for training and prediction
- **Visualization**: Automatic generation of training metrics, confusion matrix, and word clouds
- **Interactive Mode**: Test the model with your own text in real-time

## Demo Results

<table>
  <tr>
    <td><img src="assets/confusion_matrix.png" alt="Confusion Matrix" width="300"/></td>
    <td><img src="assets/training_history.png" alt="Training History" width="300"/></td>
  </tr>
  <tr>
    <td colspan="2"><img src="assets/wordclouds.png" alt="Word Clouds" width="600"/></td>
  </tr>
</table>

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Future707/spam-email-detector.git
cd spam-email-detector
```

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download NLTK Data

```bash
python -c "import nltk; nltk.download('stopwords')"
```

## Quick Start

### Option 1: Automatic Setup (Recommended)

Run everything with a single command:

```bash
python download_dataset.py
```

Then run the quick start script:

```bash
cd examples
python quick_start.py
```

This will:
- Download the SMS Spam Collection dataset
- Train the model (~5-10 minutes)
- Generate visualizations
- Test predictions
- Launch interactive mode

### Option 2: Step by Step

#### Step 1: Download Dataset

```bash
python download_dataset.py
```

Or download manually from [Kaggle SMS Spam Collection](https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset) and save as `spam.csv`

#### Step 2: Train the Model

```bash
python spam_detector.py
```

This creates:
- `spam_detector_model.h5` - Trained model
- `training_history.png` - Training metrics
- `confusion_matrix.png` - Performance visualization
- `wordclouds.png` - Word frequency visualization

#### Step 3: Use the Model

```bash
cd examples
python use_model.py
```

## Usage

### Basic Usage

```python
from spam_detector import SpamEmailDetector

# Initialize detector
detector = SpamEmailDetector()

# Load dataset and train
df = detector.load_data('spam.csv')
df = detector.preprocess_data(df)

X = detector.prepare_sequences(df['cleaned_text'].values)
y = df['label'].values

# Build and train
detector.build_model()
detector.train(X_train, y_train, X_val, y_val)

# Save model
detector.save_model('my_model.h5')
```

### Prediction

```python
from spam_detector import SpamEmailDetector

# Load trained model
detector = SpamEmailDetector()

# Load dataset to initialize tokenizer
df = detector.load_data('spam.csv')
df = detector.preprocess_data(df)
detector.prepare_sequences(df['cleaned_text'].values)

# Load model
detector.load_model('spam_detector_model.h5')

# Predict
email = "Congratulations! You've won a $1000 gift card!"
label, confidence = detector.predict(email)
print(f"{label} - {confidence:.2%}")
# Output: SPAM - 99.87%
```

## Examples

Check the `examples/` directory for more usage examples:

- `quick_start.py` - Complete pipeline in one script
- `use_model.py` - Load and use trained model with interactive mode
- `example_usage.py` - Various usage scenarios

## Model Architecture

```
Input (Text)
    ↓
Embedding Layer (128 dimensions)
    ↓
Bidirectional LSTM (64 units)
    ↓
Dropout (0.5)
    ↓
Global Max Pooling
    ↓
Dense Layer (64 units, ReLU)
    ↓
Dropout (0.5)
    ↓
Dense Layer (32 units, ReLU)
    ↓
Dropout (0.3)
    ↓
Output Layer (1 unit, Sigmoid)
```

## Performance

Typical results on SMS Spam Collection dataset:

- **Accuracy**: 98.5%
- **Precision**: 98.2%
- **Recall**: 96.8%
- **F1-Score**: 97.5%

## Project Structure

```
spam-email-detector/
│
├── spam_detector.py          # Main detector class
├── download_dataset.py       # Dataset downloader
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
├── README.md                # This file
│
├── examples/                # Usage examples
│   ├── quick_start.py       # Complete pipeline
│   ├── use_model.py         # Interactive prediction
│   └── example_usage.py     # Various examples
│
├── assets/                  # Visualizations (generated)
│   ├── confusion_matrix.png
│   ├── training_history.png
│   └── wordclouds.png
│
└── docs/                    # Documentation
```

## Dataset

This project uses the [SMS Spam Collection Dataset](https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset) from UCI Machine Learning Repository.

- **Total Messages**: 5,574
- **Spam Messages**: 747 (13.4%)
- **Ham Messages**: 4,827 (86.6%)

## Requirements

- Python 3.8+
- TensorFlow 2.x
- NumPy
- Pandas
- Matplotlib
- Seaborn
- scikit-learn
- NLTK
- WordCloud

See `requirements.txt` for specific versions.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- UCI Machine Learning Repository for the SMS Spam Collection dataset
- TensorFlow and Keras teams for the excellent deep learning framework
- The open-source community for various tools and libraries

## Author

**Nuh Hurmanlı**
- GitHub: [@Future707](https://github.com/Future707)
- Email: 2004nuh@gmail.com

## Citation

If you use this project in your research or work, please cite:

```bibtex
@software{spam_detector_2024,
  author = {Nuh Hurmanlı},
  title = {Spam Email Detector with TensorFlow},
  year = {2024},
  url = {https://github.com/Future707/spam-email-detector}
}
```

---

⭐ If you find this project helpful, please consider giving it a star!
