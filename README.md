# Student Depression Analysis & Risk Prediction 🧠🎓

A machine learning classification solution combined with data analysis to detect depression risks among students, helping educational institutions proactively support student mental health and academic performance.

---

## 📌 Problem Background

An educational institution is currently investigating a recent decline in student academic performance at the end of the semester. Preliminary assessments suggest that mental health struggles may be a significant contributing factor to this drop in grades. 

To address this challenge from a data-driven perspective, this project aims to analyze the key mental health drivers behind academic decline. Furthermore, it delivers a predictive Machine Learning model to identify whether a student is experiencing depression, enabling faculty members and counselors to provide timely intervention and academic support.

## 📈 Project Output

The primary deliverable of this project is a **Machine Learning Classification Model** capable of accurately predicting whether a student falls under the depression risk category. To ensure practical utility, the model is integrated into a **Web Deployment**, allowing teachers and school administrators to easily utilize the predictive system without writing any code.

* **Live Web App Demonstration:** [Access on Hugging Face Spaces](https://huggingface.co/spaces/muhalifikri/deployment_m2)

## 📂 Repository Outline

* `P1M2_muhalifikri.ipynb`: Main Jupyter Notebook containing Exploratory Data Analysis (EDA), missing value/outlier handling, feature engineering, and the model development pipeline.
* `P1M2_muhalifikri_inf.ipynb`: Model inference script dedicated to validating the trained model against external, unseen data.
* `P1M2_muhalifikri_conceptual.txt`: A descriptive text file covering the theoretical concepts and foundations of the machine learning algorithms used.
* `url.txt`: Centralized reference text file holding direct links to the dataset source, serialized model weights, and the deployment space.
* `Folder Deployment/`: Manifest directory containing the production application scripts, configuration files, and dependencies required for web serving.

## 📊 Dataset Overview

* **Source:** [Kaggle - Student Depression Dataset](https://www.kaggle.com/datasets/hopesb/student-depression-dataset)
* **Features:** 18 demographic, behavioral, and academic columns.
* **Dimensions:** ~27k rows (subset analyzed) with mixed occupations.
* **Data Quality Notes:** Preprocessing steps involved robust handling of missing values and treating outliers within the numerical columns.

## 🧠 Methodology

This project treats the objective as a **Supervised Learning - Binary Classification** task. To find the most robust and accurate predictor, several baseline and ensemble algorithms were trained, tuned, and compared:
* **Distance & Rule-Based Models:** K-Nearest Neighbors (KNN), Decision Tree, and Support Vector Machines (SVM).
* **Ensemble Learning:** Random Forest and Boosting techniques (designed to reduce variance and improve generalization metrics).

### Model Evaluation
Models were benchmarked against classification metrics (Accuracy, Precision, Recall, and F1-Score) to ensure a balanced trade-off, prioritizing minimizing False Negatives (missing a student who genuinely needs help).

## 🛠️ Tech Stack

* **Language & Core Libraries:** Python, NumPy, Pandas
* **Data Visualization:** Matplotlib, Seaborn
* **Machine Learning Framework:** Scikit-Learn
* **Development & Infrastructure:** VS Code, Hugging Face Spaces, Google Drive

---

## 🔗 References & Project Artifacts

* **Production Model Weights (`model_best_rf.pkl`):** [Google Drive Folder](https://drive.google.com/drive/folders/1AU3QIag9IttI_NrPfAfT11_16W-3plfw?usp=sharing)
* **Interactive Web Application:** [Hugging Face Spaces Deployment](https://huggingface.co/spaces/muhalifikri/deployment_m2)
* **Original Dataset Source:** [Kaggle Dataset](https://www.kaggle.com/datasets/hopesb/student-depression-dataset)

### 📚 Domain & Reading Material
* **Teenage Stress & Signs:** [Alodokter - Stres pada Remaja](https://www.alodokter.com/stres-pada-remaja-ketahui-tanda-dan-cara-mengatasinya)
* **Academic Stress Management:** [Harvard Summer School - Managing Stress in High School](https://summer.harvard.edu/blog/managing-stress-in-high-school/)
