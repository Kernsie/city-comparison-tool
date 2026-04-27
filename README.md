# 🌆 City Comparison Tool

An interactive web application that helps users compare cities based on customizable criteria such as rent, salary, commute, and more.

Built using Python and Streamlit, this tool allows users to adjust preferences and instantly see how city rankings change.

---

## 🚀 Live App

👉https://city-comparison-tool-finalproject.streamlit.app/ 

---

## 📊 Features

- 📋 Editable city data table
- ⚙️ Customizable criteria selection
- 🎚️ Adjustable weights for each criterion
- 🧮 Automatic normalization and scoring
- 🏆 Ranking of cities based on user preferences
- 📈 Visual comparisons using charts
- 💡 Insight section explaining results

---

## 🧠 How It Works

1. Users select criteria (e.g., Rent, Salary, Commute)
2. Each criterion is assigned a weight (importance level)
3. Data is normalized to ensure fair comparison
4. Some criteria (like rent or commute) are inverted since lower values are better
5. A total score is computed for each city
6. Cities are ranked from best to worst based on the final score

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Altair
- CSS (for custom styling)

---

## 📁 Project Structure
city-comparison-tool/
│
├── app.py # Main application
├── styling.css # Custom styles
├── city_data.csv # Dataset
├── requirements.txt # Dependencies
└── README.md # Project documentation


---

## ⚠️ Challenges

During development, one challenge was customizing the user interface using CSS.  
Some Streamlit components (such as sliders and data editors) have built-in styles that are difficult to override,
which required design adjustments to maintain a consistent look.

---

## 💡 Future Improvements

- Save user preferences
- Add more datasets
- Improve UI customization
- Add explanations for each ranking
- Deploy with a custom domain

---

## 👤 Author

**Judrich Raphael**  
Computer Science & Mathematics Student  

---

## 📌 Notes

This project was developed as part of a research study on decision-making models and interactive data applications.
