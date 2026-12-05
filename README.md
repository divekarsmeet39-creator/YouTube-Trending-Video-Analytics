# YouTube-Trending-Video-Analytics
Objective: analyze sample trending-video records across countries, genres, sentiment labels, and time.

**Data warning:** `youtube_trending_sample.csv` is synthetic educational data generated for this project. It is not a real YouTube export or current trending list.

Tools: MySQL Workbench, Python (Pandas/NumPy/Matplotlib), Jupyter Notebook, Tableau.

Sample summary: 1,225 records; 277,213,186 recorded views; 226,296 average views per record; 3.39 average trending days per video-country pair. Top category by average views: Entertainment. Top country by total views: Mexico.

Workflow: import CSV into MySQL; run SQL queries; run Python script or notebook; create Tableau dashboard using TABLEAU_DASHBOARD_GUIDE.md; use PDF report for written summary.

Sentiment is estimated with a small keyword list and may misclassify context, sarcasm, or multilingual titles. Validate any conclusions against a genuine dataset before presenting them as real-world findings.

Files: CSV dataset, SQL queries, Python script, Jupyter Notebook, Tableau guide, PDF report, PNG charts.
The package does not contain a native `.twb`/`.twbx` workbook; create and save it in Tableau before claiming the dashboard is complete.
