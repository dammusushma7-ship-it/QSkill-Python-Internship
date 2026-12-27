Task 3 - Sentiment Analysis Web Application

# Sentiment Analysis Web Application

**QSkill Python Development Internship – Task 3**

## 1. About the Project

I developed this project using Python to analyse the sentiment of user-entered text. The application identifies whether the given text expresses a positive, negative, or neutral sentiment.

I used the Flask framework to create the web application and the TextBlob library to perform sentiment analysis. It also calculates polarity and subjectivity scores to provide a better understanding of the entered text.

## 2. Technologies Used

- Python – Main programming language
- Flask – Web application development
- TextBlob – Sentiment analysis
- NLTK – Text processing support
- HTML – Webpage structure
- CSS – Webpage styling

## 3. Features

- Accepts text entered by the user.
- Identifies positive, negative, and neutral sentiments.
- Calculates polarity scores ranging from -1 to +1.
- Calculates subjectivity scores ranging from 0 to 1.
- Displays the analysis results on the webpage.
- Provides a simple and user-friendly interface.

## 4. Working Process

The application allows users to enter a sentence in the text box and click the Analyze Sentiment button.

The entered text is processed using TextBlob, which calculates its polarity and subjectivity scores.

Based on the polarity score, the application classifies the text into three categories:

- Positive: Polarity greater than 0.
- Negative: Polarity less than 0.
- Neutral: Polarity equal to 0.

Finally, the sentiment classification and both scores are displayed on the webpage.

## 5. User Interface

I designed the webpage using HTML and CSS with a simple and clean layout.

The interface includes:
- A text area to enter sentences.
- An Analyze Sentiment button.
- A separate result section to display the sentiment and scores.
- A gradient background with a centered white container.

## 6. Project Structure

```text
Task3_Sentiment_Analysis/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── screenshots/
    ├── positive.png
    ├── negative.png
    └── neutral.png
```

## 7. Requirements

The following software and libraries are required to run this project:

- Python 3.12
- Flask
- TextBlob
- NLTK
- A web browser

## 8. How to Run the Project

**Step 1: Clone or download the project.**

**Step 2: Install the required libraries.**

```bash
pip install -r requirements.txt
```

**Step 3: Run the application.**

```bash
python app.py
```

**Step 4: Open the application in your browser.**

```text
http://127.0.0.1:5000
```

Enter a sentence and click Analyze Sentiment to view the result.

## 9. Testing

I tested the application with different sentences to verify all three sentiment categories.

| Input Text | Expected Result |
|---|---|
| I love this product. | Positive |
| I hate this product. It is very bad. | Negative |
| The book is on the table. | Neutral |

The application successfully classified all three sentences and displayed their polarity and subjectivity scores.

## 10. Conclusion

Through this project, I gained practical experience in developing a web application using Flask and performing sentiment analysis using TextBlob. I also learned how to handle user input, process text, calculate sentiment scores, and display the results through a webpage.

This project helped me improve my understanding of Python libraries and web application development.
