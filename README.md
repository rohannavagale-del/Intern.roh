 CRYPTO TRADER BEHAVIOUR VS MARKET SENTIMENT ANALYSIS:

Project Overview:

This project explores how Bitcoin market sentiment (Fear & Greed Index) relates to trader behavior and profitability.
The goal is to understand whether traders perform differently during Fear vs Greed market conditio and whether their trading behavior changes based on sentiment.

Two datasets were used:

* Fear & Greed Index dataset (market sentiment)
* Historical trading data (trader activity and PnL)

The datasets were merged by date so that each trade could be analyzed together with the market sentiment on that day.


 Data Preparation:

The following steps were performed during data preparation:

* Loaded both datasets using pandas
* Checked the number of rows and columns
* Checked for missing values and duplicates
* Converted timestamps to date format
* Merged both datasets using the date column

After merging, several metrics were calculated:

* Daily PnL per trader
* Win rate
* Average trade size
* Number of trades per day
* Long vs Short ratio



Analysis :

The main goal of the analysis was to see how trading activity and performance change under different market sentiment conditions.

The following visualizations were created:

1. PnL by Sentiment :

File: `pnl_sentiment.png`

This chart shows the average profit or loss of trades during different sentiment conditions.

2. Long vs Short Trades by Sentiment:

File: `long_short_chart.png`

This chart compares the number of long and short trades during different market sentiment periods.

3. Number of Trades by Sentiment:

File: `trade_frequency.png`

This chart shows how trading activity changes during Extreme Fear, Fear, Neutral, Greed, and Extreme Greed periods.



Key Insights:

Insight 1

Trading activity is highest during Fear periods, which suggests traders become more active when markets are volatile.

Insight 2

Long positions appear more frequently during Greed sentiment, indicating traders expect upward price movement.

Insight 3

Profitability tends to be more stable during Greed markets, while Fear periods show more variation in performance.



Strategy Ideas

Strategy 1 – Sentiment Based Positioning

When the market shows Greed sentiment, traders may benefit from focusing more on long positions because bullish sentiment often supports upward price movement.

Strategy 2 – Risk Control During Fear

During Fear or Extreme Fear periods, traders should consider reducing position sizes or limiting aggressive trades because volatility is higher.


 How to Run the Project:

Install the required libraries:


pip install pandas matplotlib scikit-learn streamlit


Run the analysis notebook:


jupyter notebook analysis.ipynb


(Optional) Run the Streamlit dashboard:


streamlit run app.py


Project Structure:


data/
    fear_greed_index.csv
    historical_data.csv

notebook/
    analysis.ipynb

charts/
    pnl_sentiment.png
    long_short_chart.png
    trade_frequency.png

app.py
README.md


 Conclusion:

This project shows that market sentiment can influence trader behavior and trading outcomes.
By combining sentiment data with trading activity, it is possible to observe patterns in how traders react during Fear and Greed periods and develop simple sentiment-based strategies.
