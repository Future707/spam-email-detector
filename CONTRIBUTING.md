# Contributing to Spam Email Detector

First off, thank you for considering contributing to this project! 🎉

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [How Can I Contribute?](#how-can-i-contribute)
3. [Development Setup](#development-setup)
4. [Coding Standards](#coding-standards)
5. [Commit Messages](#commit-messages)
6. [Pull Request Process](#pull-request-process)

## Code of Conduct

This project adheres to a Code of Conduct. By participating, you are expected to uphold this code:

- Be respectful and inclusive
- Welcome newcomers and encourage diverse perspectives
- Focus on what is best for the community
- Show empathy towards other community members

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce**
- **Expected vs actual behavior**
- **Environment details** (OS, Python version, TensorFlow version)
- **Code samples or error messages**

**Example:**

```markdown
**Bug:** Model fails to load on Windows 11

**Environment:**
- OS: Windows 11
- Python: 3.10.5
- TensorFlow: 2.12.0

**Steps to reproduce:**
1. Train model with `python spam_detector.py`
2. Try to load with `detector.load_model('spam_detector_model.h5')`

**Error:**
```
OSError: Unable to open file
```

**Expected:** Model should load successfully
```

### Suggesting Enhancements

Enhancement suggestions are welcome! Include:

- **Clear use case**
- **Expected behavior**
- **Why this enhancement would be useful**
- **Possible implementation approach**

### Pull Requests

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Make your changes**
4. **Add tests** if applicable
5. **Update documentation**
6. **Commit your changes** (`git commit -m 'Add some AmazingFeature'`)
7. **Push to the branch** (`git push origin feature/AmazingFeature`)
8. **Open a Pull Request**

## Development Setup

### 1. Fork and Clone

```bash
git clone https://github.com/YOUR_USERNAME/spam-email-detector.git
cd spam-email-detector
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Development dependencies
```

### 4. Download Dataset

```bash
python download_dataset.py
```

### 5. Run Tests

```bash
pytest tests/
```

## Coding Standards

### Python Style Guide

We follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guide:

- 4 spaces for indentation (no tabs)
- 79 characters max line length
- Use descriptive variable names
- Add docstrings to functions and classes

**Example:**

```python
def predict_email_spam(text: str) -> tuple[str, float]:
    """
    Predict if an email is spam.

    Args:
        text: Email text to classify

    Returns:
        tuple: (label, confidence) where label is 'SPAM' or 'HAM'
    """
    # Implementation
    pass
```

### Type Hints

Use type hints for function parameters and return values:

```python
from typing import List, Tuple

def process_emails(emails: List[str]) -> List[Tuple[str, float]]:
    """Process multiple emails"""
    return [(predict(email)) for email in emails]
```

### Documentation

- Add docstrings to all public functions and classes
- Update README.md if adding new features
- Add examples in `examples/` directory
- Update API documentation if changing interfaces

### Testing

Write tests for new features:

```python
import pytest
from spam_detector import SpamEmailDetector

def test_spam_detection():
    detector = SpamEmailDetector()
    # Load model...
    label, confidence = detector.predict("Win free money!")
    assert label == "SPAM"
    assert confidence > 0.8
```

## Commit Messages

Follow conventional commits format:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, no logic change)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**

```
feat(detector): add batch prediction support

Add ability to predict multiple emails at once for better performance.

Closes #123
```

```
fix(preprocessing): handle empty text inputs

Previously crashed on empty strings, now returns appropriate error.

Fixes #456
```

## Pull Request Process

### Before Submitting

- [ ] Code follows the style guide
- [ ] Tests pass locally
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] Commit messages follow conventions
- [ ] No merge conflicts with main branch

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
How was this tested?

## Checklist
- [ ] Code follows style guide
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] All tests pass
```

### Review Process

1. **Automated checks** must pass (CI/CD)
2. **Code review** by at least one maintainer
3. **Testing** on multiple platforms if applicable
4. **Approval** from maintainer
5. **Merge** by maintainer

### After Merge

- Your contribution will be acknowledged in the changelog
- You'll be added to the contributors list

## Development Workflow

### Feature Development

```bash
# 1. Update main branch
git checkout main
git pull origin main

# 2. Create feature branch
git checkout -b feature/my-feature

# 3. Make changes and commit
git add .
git commit -m "feat: add my feature"

# 4. Push to fork
git push origin feature/my-feature

# 5. Create pull request on GitHub
```

### Bug Fix

```bash
# 1. Create fix branch
git checkout -b fix/bug-description

# 2. Fix the bug and add test
# ... make changes ...

# 3. Commit and push
git commit -m "fix: resolve bug description"
git push origin fix/bug-description

# 4. Create pull request
```

## Project Structure

Understanding the project structure:

```
spam-email-detector/
├── spam_detector.py      # Main detector class
├── download_dataset.py   # Dataset downloader
├── requirements.txt      # Dependencies
├── examples/            # Usage examples
│   ├── quick_start.py
│   ├── use_model.py
│   └── example_usage.py
├── tests/               # Test files
│   ├── test_detector.py
│   └── test_preprocessing.py
├── docs/                # Documentation
│   ├── API.md
│   ├── DEPLOYMENT.md
│   └── ...
└── assets/              # Images and resources
```

## Questions?

- **GitHub Issues**: [Create an issue](https://github.com/Future707/spam-email-detector/issues)
- **Discussions**: [Join the discussion](https://github.com/Future707/spam-email-detector/discussions)
- **Email**: 2004nuh@gmail.com

## Recognition

Contributors will be recognized in:

- README.md contributors section
- CHANGELOG.md for each release
- GitHub contributors page

Thank you for contributing! 🙏
