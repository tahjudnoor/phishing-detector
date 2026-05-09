# Phishing URL Detection System

A simple machine learning-based phishing URL detector built using Python, Flask, and Random Forest Classifier.  
This project analyzes URLs using basic phishing indicators and predicts whether a website is safe or phishing.

## Features
- Detects phishing URLs using Machine Learning
- Web interface using Flask
- Extracts URL-based security features
- Trained using Random Forest Classifier
- Beginner-friendly cybersecurity project

## Technologies Used
- Python
- Flask
- Scikit-learn
- Pandas
- Pickle

## Project Structure
```bash
├── app.py
├── extract_features.py
├── train_model.py
├── phishing.csv
├── phishing_model.pkl
```

## How It Works
The system:
1. Takes a URL input from the user
2. Extracts phishing-related features
3. Sends features to the trained ML model
4. Predicts whether the URL is:
   - ✅ Safe Website
   - ❌ Phishing Website

## Extracted Features
The model checks:
- URL Length
- Presence of `@` symbol
- Use of `-` in domain
- Fake HTTPS token in domain
- Number of subdomains

## Model Training
The model is trained using:
- Random Forest Classifier
- Train/Test Split from Scikit-learn

Run:
```bash
python train_model.py
```

## Running the Application

Start the Flask server:

```bash
python app.py
```

Then open:

```bash
http://127.0.0.1:5000
```

## Sample Output

```bash
✅ Safe Website
```

or

```bash
❌ Phishing Website
```

## Security Concepts Demonstrated
- Phishing Detection
- URL Analysis
- Feature Engineering
- Machine Learning in Cybersecurity
- Web Security Awareness

## Educational Purpose
This project is developed for:
- Cybersecurity learning
- Phishing awareness
- Academic demonstrations
- Beginner ML security projects

## Future Improvements
- Add real-time URL reputation lookup
- Improve feature extraction
- Add WHOIS analysis
- Use Deep Learning models
- Add database logging
- Deploy online using cloud hosting

## Author
Tahjud Noor  
BTech CSE Student at Lovely Professional University  
Interested in Cybersecurity and Malware Analysis
