# Phishing URL Detection System

 1. Project Overview
This project is a machine-learning-based phishing URL detection system. It analyzes URL characteristics and predicts whether a URL looks legitimate or suspicious.

 2. Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib

 3. Project Features
- URL feature extraction
- Suspicious keyword detection
- HTTPS and IP address checks
- Random Forest machine-learning model
- URL classification
- Explanation of suspicious indicators
- Interactive Streamlit web interface

 4. Project Structure
```text
Project1_Phishing_Detection/
│
├── app.py
├── data/
│   ├── urls.csv
│   ├── url_features.csv
│   └── phishing_model.pkl
│
├── src/
│   ├── feature_extraction.py
│   ├── check_dataset.py
│   ├── create_features.py
│   ├── train_model.py
│   ├── save_model.py
│   └── predict_url.py
│
├── screenshots/
└── README.md
```

 5. Installation
Install the required libraries:

```bash
python -m pip install pandas numpy scikit-learn streamlit joblib
```

 6. How to Run
Open the terminal in the project folder and run:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

 7. Model
The project uses a Random Forest Classifier trained using extracted URL features.

The initial practice dataset contains 20 synthetic URLs.

 8. Testing
The application was tested using:
- http://account-verify.test
- https://www.example.test

 9. Limitations
- The initial dataset is small and synthetic.
- Model evaluation does not establish real-world accuracy.
- URL indicators cannot prove that a website is malicious or safe.
- The application does not visit or inspect the destination website.

 10. Disclaimer
This project is developed for educational and cybersecurity learning purposes only.