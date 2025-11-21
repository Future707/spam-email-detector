"""
Dataset downloader for Spam Email Detector.
Downloads the SMS Spam Collection dataset using kagglehub and prepares it for training.
"""

import kagglehub
import os
import shutil
import pandas as pd


def download_sms_spam_dataset():
    """
    Download the SMS Spam Collection dataset from Kaggle.
    """
    print("=" * 70)
    print("DOWNLOADING SMS SPAM DATASET")
    print("=" * 70)

    try:
        # Download latest version
        print("\nDownloading dataset from Kaggle...")
        path = kagglehub.dataset_download("thedevastator/sms-spam-collection-a-more-diverse-dataset")

        print(f"\nDataset downloaded successfully!")
        print(f"Path to dataset files: {path}")

        return path

    except Exception as e:
        print(f"\nError downloading dataset: {e}")
        print("\nAlternative: You can manually download from:")
        print("https://www.kaggle.com/datasets/thedevastator/sms-spam-collection-a-more-diverse-dataset")
        return None


def find_csv_file(directory):
    """
    Find CSV file in the downloaded directory.
    """
    print(f"\nSearching for CSV files in: {directory}")

    csv_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.csv'):
                csv_path = os.path.join(root, file)
                csv_files.append(csv_path)
                print(f"  Found: {file}")

    return csv_files


def prepare_dataset(dataset_path, output_file='spam.csv'):
    """
    Prepare the dataset for training by copying and formatting it.
    """
    print("\n" + "=" * 70)
    print("PREPARING DATASET")
    print("=" * 70)

    # Find CSV files
    csv_files = find_csv_file(dataset_path)

    if not csv_files:
        print("\nNo CSV files found in the downloaded dataset!")
        return False

    # Use the first CSV file found
    source_file = csv_files[0]
    print(f"\nUsing file: {source_file}")

    try:
        # Read the CSV file
        print("\nReading dataset...")
        df = pd.read_csv(source_file, encoding='latin-1')

        print(f"Dataset shape: {df.shape}")
        print(f"Columns: {list(df.columns)}")
        print(f"\nFirst few rows:")
        print(df.head())

        # Standardize column names
        print("\nStandardizing dataset format...")

        # Handle different possible column names
        if 'v1' in df.columns and 'v2' in df.columns:
            df = df[['v1', 'v2']]
            df.columns = ['label', 'text']
        elif 'Category' in df.columns and 'Message' in df.columns:
            df = df[['Category', 'Message']]
            df.columns = ['label', 'text']
        elif 'label' in df.columns and 'message' in df.columns:
            df.columns = ['label', 'text']
        elif len(df.columns) >= 2:
            # Use first two columns
            df = df.iloc[:, :2]
            df.columns = ['label', 'text']

        # Ensure labels are 'spam' or 'ham'
        df['label'] = df['label'].str.lower().str.strip()

        # Remove any extra columns
        df = df[['label', 'text']]

        # Remove duplicates
        original_size = len(df)
        df = df.drop_duplicates()
        print(f"Removed {original_size - len(df)} duplicates")

        # Remove empty messages
        df = df[df['text'].str.len() > 0]

        # Save to current directory
        current_dir = os.getcwd()
        output_path = os.path.join(current_dir, output_file)
        df.to_csv(output_path, index=False)

        print(f"\n✓ Dataset prepared successfully!")
        print(f"✓ Saved to: {output_path}")
        print(f"✓ Total samples: {len(df)}")
        print(f"✓ Spam: {(df['label'] == 'spam').sum()}")
        print(f"✓ Ham: {(df['label'] == 'ham').sum()}")

        return True

    except Exception as e:
        print(f"\nError preparing dataset: {e}")

        # Try to copy the file as-is
        try:
            print("\nAttempting to copy file as-is...")
            current_dir = os.getcwd()
            output_path = os.path.join(current_dir, output_file)
            shutil.copy(source_file, output_path)
            print(f"✓ Dataset copied to: {output_path}")
            print("  Note: You may need to manually verify the format")
            return True
        except Exception as e2:
            print(f"Error copying file: {e2}")
            return False


def verify_dataset(file_path='spam.csv'):
    """
    Verify the dataset is in the correct format.
    """
    print("\n" + "=" * 70)
    print("VERIFYING DATASET")
    print("=" * 70)

    if not os.path.exists(file_path):
        print(f"\n✗ File not found: {file_path}")
        return False

    try:
        df = pd.read_csv(file_path, encoding='latin-1')

        print(f"\n✓ File exists: {file_path}")
        print(f"✓ Shape: {df.shape}")
        print(f"✓ Columns: {list(df.columns)}")

        # Check for required columns
        if 'label' not in df.columns or 'text' not in df.columns:
            print("\n✗ Warning: Expected columns 'label' and 'text' not found")
            print(f"  Found columns: {list(df.columns)}")
            return False

        # Check labels
        unique_labels = df['label'].unique()
        print(f"✓ Unique labels: {unique_labels}")

        if not all(label in ['spam', 'ham', 0, 1] for label in unique_labels):
            print(f"\n✗ Warning: Unexpected label values: {unique_labels}")
            print("  Expected: 'spam', 'ham', 0, or 1")

        print("\n✓ Dataset verification passed!")
        return True

    except Exception as e:
        print(f"\n✗ Error verifying dataset: {e}")
        return False


def main():
    """
    Main function to download and prepare the dataset.
    """
    print("\n" + "=" * 70)
    print("SMS SPAM DATASET DOWNLOADER")
    print("=" * 70)
    print("\nThis script will:")
    print("  1. Download the SMS Spam Collection dataset from Kaggle")
    print("  2. Prepare and format the dataset")
    print("  3. Save it as 'spam.csv' in the current directory")
    print("\nNote: You need to have Kaggle API credentials configured.")
    print("=" * 70)

    # Download dataset
    dataset_path = download_sms_spam_dataset()

    if dataset_path is None:
        print("\n✗ Dataset download failed!")
        print("\nManual download instructions:")
        print("1. Go to: https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset")
        print("2. Download the dataset")
        print("3. Extract and save as 'spam.csv' in this directory")
        return

    # Prepare dataset
    success = prepare_dataset(dataset_path)

    if not success:
        print("\n✗ Dataset preparation failed!")
        return

    # Verify dataset
    verify_dataset()

    print("\n" + "=" * 70)
    print("SETUP COMPLETE!")
    print("=" * 70)
    print("\nYou can now run the spam detector:")
    print("  python spam_detector.py")
    print("\nOr try the examples:")
    print("  python example_usage.py")
    print("=" * 70)


if __name__ == "__main__":
    main()
