# kmeans-happiness-app
this is my trained model with cluster algorithm

🌍 Country Happiness Clustering — K-Means

Overview

This project uses K-Means Clustering (unsupervised learning) to group countries based on happiness-related socioeconomic factors, without using any predefined labels.

🔗 Live App:https://kmeans-happiness-app-d4eupdyhz7grermsj3mukz.streamlit.app/

Dataset
Source: World Happiness Report 2019 (Kaggle)
Approach
Features scaled using StandardScaler (K-Means is distance-based, so scaling matters)
Optimal number of clusters (k=2) selected using Silhouette Score comparison across k=2 to k=5
Model: KMeans (n_clusters=2)
Clusters interpreted by comparing average Happiness Score per cluster


Tech Stack
Python, scikit-learn, pandas, Streamlit (for the web app)


Python, scikit-learn, pandas, Streamlit (for the web app)
