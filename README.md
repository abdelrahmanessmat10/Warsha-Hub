# Warsha Hub 🚀

Warsha Hub is an educational social media platform that simulates real-world social networks using **graph algorithms**, **machine learning techniques**, and an **interactive GUI**.  
The project focuses on how modern social platforms manage user relationships, recommendations, and content delivery using efficient data structures and algorithms.

---

## 📌 Overview

Warsha Hub integrates **graph theory**, **AI-based recommendations**, and **database systems** to deliver personalized content, smart follow suggestions, and interactive social network visualization.

Users are modeled as nodes in a graph, relationships as edges, and interactions are analyzed using multiple algorithms to mimic real social media behavior in a scalable and educational way.

---

## ✨ Key Features

### 🔗 Social Graph Engine
- Users represented using an **Adjacency Matrix**
- **Degree of Separation** calculation using BFS
- **Centrality analysis** to identify influential users
- Efficient follow / unfollow updates

### 📰 Personalized Feed Engine
- Feed ranking based on:
  - User popularity
  - Engagement metrics
  - Time-decay factor
- Implemented using **Merge Sort** for efficient post ordering

### 🔍 Fast User Search
- **Trie (Prefix Tree)** implementation
- Real-time username auto-complete
- Optimized for fast lookup

### 🤝 Follow Recommendation System
- Hybrid recommendation model using:
  - **Jaccard Similarity** (mutual connections)
  - **Cosine Similarity** (interaction similarity)
- Produces relevant and explainable follow suggestions

### 🤖 AI-Based Prediction
- **K-Nearest Neighbors (KNN)** model
- Predicts likelihood of a user following another user
- Demonstrates practical machine learning integration

### 📊 Graph Visualization
- Interactive, physics-based social network visualization
- Real-time updates reflecting graph changes

### 🗄️ Data Management & Optimization
- **SQLite3** database for persistent storage
- **Huffman Coding** for data compression
- Optimized data storage and retrieval

---

## 🧠 Algorithms & Data Structures Used

- Breadth-First Search (BFS)
- Adjacency Matrix
- Trie (Prefix Tree)
- Merge Sort
- Jaccard Similarity
- Cosine Similarity
- K-Nearest Neighbors (KNN)
- Huffman Coding

---

## 🖥️ Application Features

- User authentication (login / signup)
- Personalized post feed
- Create, like, dislike, and comment on posts
- User search with auto-complete
- Follow / unfollow users
- Real-time messaging
- Theme and account settings
- Social graph visualization
- AI prediction and analysis mode

---

## 🧱 Tech Stack

| Layer | Technology |
|------|-----------|
| Frontend | PySide6 (Qt) |
| Backend | Python (Core Engine) |
| Machine Learning | Python (NumPy, scikit-learn – KNN) |
| Database | SQLite3 |
| Visualization | matplotlib |

---

## 👤 My Contributions

### 🔹 Graph Algorithms & Network Logic
- Designed and implemented the social graph using an adjacency matrix
- Implemented BFS-based degree of separation
- Developed centrality metrics to analyze user influence
- Handled relationship updates for follow/unfollow actions

### 🔹 Personalized Feed Engine
- Designed the feed ranking logic
- Combined popularity, engagement, and time-decay factors

### 🔹 System Integration
- Integrated graph logic with feed generation and user interactions
- Optimized performance-critical components

### 🔹 Documentation
- Structured and wrote technical documentation
- Ensured clean, modular, and readable code design

---

## 🛠️ Installation (High-Level)

### Requirements
- Python 3.x
- PySide6
- NumPy
- scikit-learn
- matplotlib
- SQLite3

### Steps
1. Install required Python dependencies
2. Run the GUI application from the main entry file

---

## 👥 Team

- **Abdulrahman Gomaa** – Database, Trie Search, KNN Model, Recommendations  
- **Abdelrahman Essmat** – Graph Algorithms, Feed Engine, System Integration, Documentation  
- **Mohamed Wageeh** – Huffman Coding, Database Optimization  
- **Ziad Ahmed** – Graph Visualization, GUI Design  
- **Seif Haytham** – GUI Design, Messaging, Integration  

---

## 📚 Purpose

This project was developed for educational purposes to demonstrate:
- Graph-based social network modeling
- Machine learning integration
- Efficient data structures and algorithms
- End-to-end GUI and backend system design

---

## 📜 License

Educational use only.

⭐ If you like this project, consider giving it a star!
