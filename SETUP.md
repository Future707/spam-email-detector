# Setup Guide

Complete setup instructions for the Spam Email Detector project.

## Table of Contents

1. [System Requirements](#system-requirements)
2. [Installation](#installation)
3. [Dataset Setup](#dataset-setup)
4. [Training the Model](#training-the-model)
5. [Using the Model](#using-the-model)
6. [Troubleshooting](#troubleshooting)

## System Requirements

### Minimum Requirements

- **OS**: Windows 10/11, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **RAM**: 4 GB (8 GB recommended)
- **Storage**: 500 MB free space
- **Python**: 3.8 or higher

### Recommended Requirements

- **RAM**: 8 GB or more
- **GPU**: CUDA-compatible GPU (optional, for faster training)
- **Storage**: 1 GB free space

## Installation

### Step 1: Check Python Version

```bash
python --version
```

Make sure you have Python 3.8 or higher.

### Step 2: Clone the Repository

```bash
git clone https://github.com/Future707/spam-email-detector.git
cd spam-email-detector
```

### Step 3: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 5: Download NLTK Data

```bash
python -c "import nltk; nltk.download('stopwords')"
```

## Dataset Setup

### Option A: Automatic Download (Recommended)

```bash
python download_dataset.py
```

This script will:
1. Download the SMS Spam Collection dataset from Kaggle
2. Save it as `spam.csv`
3. Verify the file integrity

### Option B: Manual Download

1. Visit [Kaggle SMS Spam Collection](https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset)
2. Download the dataset (you may need a Kaggle account)
3. Extract the CSV file
4. Rename it to `spam.csv`
5. Place it in the project root directory

### Verify Dataset

```bash
python -c "import pandas as pd; df = pd.read_csv('spam.csv'); print(f'Loaded {len(df)} emails')"
```

## Training the Model

### Quick Training

```bash
python spam_detector.py
```

This will:
- Load and preprocess the data (~30 seconds)
- Train the model (~5-10 minutes on CPU, ~1-2 minutes on GPU)
- Generate visualizations
- Save the trained model as `spam_detector_model.h5`

### Training Output

You should see:
```
======================================================================
SPAM EMAIL DETECTOR WITH TENSORFLOW
======================================================================
Loading data...
Dataset loaded: 5574 emails
Spam emails: 747
Ham emails: 4827
Preprocessing data...
...
Model saved to spam_detector_model.h5
```

### Training Time

- **CPU**: 5-10 minutes
- **GPU**: 1-2 minutes
- **Apple M1/M2**: 2-4 minutes

## Using the Model

### Interactive Mode

```bash
cd examples
python use_model.py
```

This will:
1. Load the trained model
2. Test on sample emails
3. Enter interactive mode where you can type your own emails

### Python Script

Create a new file `my_detector.py`:

```python
from spam_detector import SpamEmailDetector

# Initialize and load model
detector = SpamEmailDetector()

# Load dataset to initialize tokenizer
df = detector.load_data('spam.csv')
df = detector.preprocess_data(df)
detector.prepare_sequences(df['cleaned_text'].values)

# Load trained model
detector.load_model('spam_detector_model.h5')

# Test
emails = [
    "Win a free iPhone!",
    "Meeting tomorrow at 3pm"
]

for email in emails:
    label, confidence = detector.predict(email)
    print(f"{email}: {label} ({confidence:.2%})")
```

## Troubleshooting

### Issue: Module Not Found

**Error:**
```
ModuleNotFoundError: No module named 'tensorflow'
```

**Solution:**
```bash
pip install tensorflow
```

### Issue: NLTK Data Not Found

**Error:**
```
LookupError: Resource stopwords not found
```

**Solution:**
```bash
python -c "import nltk; nltk.download('stopwords')"
```

### Issue: CSV File Not Found

**Error:**
```
FileNotFoundError: spam.csv not found
```

**Solution:**
```bash
python download_dataset.py
```

### Issue: Out of Memory

**Error:**
```
ResourceExhaustedError: OOM when allocating tensor
```

**Solution:**
Reduce batch size in the training script:

```python
detector.train(X_train, y_train, X_val, y_val, batch_size=16)  # Default is 32
```

### Issue: Training Too Slow

**Solutions:**

1. **Use GPU**: Install TensorFlow GPU version
   ```bash
   pip install tensorflow[and-cuda]
   ```

2. **Reduce epochs**: Edit `spam_detector.py`
   ```python
   history = detector.train(..., epochs=10)  # Default is 20
   ```

3. **Increase batch size** (if you have enough RAM):
   ```python
   history = detector.train(..., batch_size=64)  # Default is 32
   ```

### Issue: Model Not Loading

**Error:**
```
FileNotFoundError: spam_detector_model.h5 not found
```

**Solution:**
Train the model first:
```bash
python spam_detector.py
```

### Issue: ImportError on Windows

**Error:**
```
ImportError: DLL load failed
```

**Solution:**
Install Microsoft Visual C++ Redistributable:
- Download from [Microsoft website](https://aka.ms/vs/17/release/vc_redist.x64.exe)
- Install and restart

### Issue: Permission Denied (Linux/macOS)

**Error:**
```
PermissionError: [Errno 13] Permission denied
```

**Solution:**
```bash
chmod +x spam_detector.py
```

## Additional Configuration

### Using Custom Dataset

If you have your own dataset:

1. Format your CSV file with columns: `text` and `label`
2. Labels should be: 0 (ham) or 1 (spam)
3. Update the file path in the script

```python
df = detector.load_data('your_dataset.csv')
```

### Custom Model Parameters

```python
# Initialize with custom parameters
detector = SpamEmailDetector(
    max_words=10000,  # Vocabulary size (default: 5000)
    max_len=300       # Max sequence length (default: 200)
)

# Train with custom parameters
detector.train(
    X_train, y_train, X_val, y_val,
    epochs=30,        # More epochs (default: 20)
    batch_size=64     # Larger batches (default: 32)
)
```

## Next Steps

1. ✅ Setup complete
2. ✅ Model trained
3. Try the examples in `examples/` directory
4. Customize the model for your needs
5. Deploy the model (see deployment guide)

## Getting Help

- **Issues**: [GitHub Issues](https://github.com/Future707/spam-email-detector/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Future707/spam-email-detector/discussions)
- **Email**: 2004nuh@gmail.com

---

Good luck with your spam detection project! 🚀
