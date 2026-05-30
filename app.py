from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route('/')
def home():

    # Read CSV file
    data = pd.read_csv('data.csv', encoding='utf-8-sig')

    # Convert data into list
    books = data.values.tolist()

    return render_template('index.html', books=books)

if __name__ == '__main__':
    app.run(debug=True)

