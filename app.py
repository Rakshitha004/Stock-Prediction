from flask import Flask, render_template, request
import yfinance as yf
import matplotlib
matplotlib.use('Agg')   # Use non-GUI backend
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    plot_url = None
    if request.method == "POST":
        stock = request.form["stock"]

        # Fetch data
        df = yf.download(stock, start="2000-01-01", end="2024-11-01")

        # Plot data
        plt.figure(figsize=(10,5))
        plt.plot(df.index, df["Close"], label="Close Price")
        plt.legend()

        # Save plot
        plot_path = "static/stock_prediction.png"
        plt.savefig(plot_path)
        plt.close()

        plot_url = "/" + plot_path

    return render_template("index.html", plot_url=plot_url)

if __name__ == "__main__":
    app.run(debug=True)



    