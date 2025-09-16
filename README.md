# CORD-19 Data Explorer

This project explores COVID-19 research publications using the **CORD-19 metadata dataset**.

## Data Source
The metadata file was obtained from the CORD-19 research challenge on Kaggle:  
[CORD-19 metadata.csv on Kaggle](https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge?select=metadata.csv#)

## Contents  
1. **Data Analysis (Jupyter Notebook)**
   - Data loading and cleaning  
   - Publications distribution by source  
   - Number of publications over time (2000–2024)  
   - Top publishing journals  
   - Word cloud of paper titles  

2. **Streamlit Application**  
   - Title and description  
   - Data preview with checkbox  
   - Year range slider for filtering  
   - Visualizations:  
     - Publications by year  
     - Top journals  
     - Word cloud  

3. **How to Run the App**  
   ```bash
   streamlit run app.py
