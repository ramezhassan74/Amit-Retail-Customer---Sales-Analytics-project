### 📌 Project Overview
This project implements an **End-to-End Retail Analytics System** that integrates a transactional database (SQL Server) with an analytical data warehouse (MongoDB). It aims to provide actionable insights into customer behavior, sales performance, and inventory management using advanced Machine Learning techniques.

### 🏗️ Architecture
The system follows a modern data engineering pipeline:
1.  **OLTP Layer (SQL Server):** Normalized schema for transactional integrity.
2.  **ETL Pipeline:** Python scripts to extract, clean, and sync data to NoSQL.
3.  **OLAP Layer (MongoDB):** Denormalized collections for fast analytics.
4.  **Machine Learning Layer:** Six predictive models for segmentation and forecasting.

### ✨ Key Features & Results
| Module | Model / Algorithm | Accuracy / Result |
| :--- | :--- | :--- |
| **Customer Segmentation** | DBSCAN Clustering | Identified **8 distinct clusters** based on spending behavior. |
| **Classification** | Random Forest | **99% Accuracy** in assigning new customers to segments. |
| **Product Recommendation** | XGBoost Classifier | **93% Accuracy** in predicting purchase likelihood. |
| **Profit Prediction** | XGBoost Regressor | **R² = 0.99** for forecasting branch profitability. |
| **Demand Forecasting** | Prophet & SARIMAX | 30-day sales forecast with confidence intervals. |
| **Sentiment Analysis** | Logistic Regression (TF-IDF) | Analyzed customer reviews (Positive/Negative/Neutral). |

### 🛠️ Tech Stack
* **Languages:** Python.
* **Databases:** SQL Server, MongoDB.
* **Libraries:** Pandas, NumPy, Scikit-learn, XGBoost, Prophet, PyODBC, PyMongo.
* **Tools:** Jupyter Notebooks.

### 🚀 How to Run
1.  **Setup Databases:** Ensure SQL Server and MongoDB services are running.
2.  **Generate Data:** Run `Sql server sqhema.py` to populate SQL Server with synthetic data.
3.  **Run ETL:** Execute `RetailAnalyticsWarehouse.ipynb` to migrate data to MongoDB.
4.  **Train Models:** Run the specific analytics notebooks (e.g., `Customer Segmentation.ipynb`, `Product Purchase Prediction.ipynb`).

---

## 🇪🇬 وصف المشروع بالعربية

### 📌 نبذة عن المشروع
هذا المشروع عبارة عن **نظام تحليلي متكامل لبيانات التجزئة (Retail Analytics)**، يدمج بين قواعد البيانات العلائقية (SQL Server) ومستودعات البيانات التحليلية (MongoDB). يهدف النظام إلى استخراج رؤى قيمة حول سلوك العملاء، أداء المبيعات، وإدارة المخزون باستخدام تقنيات تعلم الآلة المتقدمة.

### 🏗️ هيكلية النظام
يعتمد النظام على خط إنتاج بيانات (Data Pipeline) حديث:
1.  **طبقة المعاملات (OLTP):** قاعدة بيانات SQL Server بتصميم Normalized لضمان سلامة البيانات.
2.  **عمليات ETL:** سكربتات Python لاستخراج وتنظيف ومزامنة البيانات مع قاعدة بيانات NoSQL.
3.  **طبقة التحليل (OLAP):** قاعدة بيانات MongoDB بتصميم Denormalized للتحليل السريع.
4.  **طبقة الذكاء الاصطناعي:** 6 نماذج تنبؤية لتقسيم العملاء وتوقع الأرباح.

### ✨ أهم المميزات والنتائج
| الوحدة (Module) | الخوارزمية المستخدمة | الدقة / النتيجة |
| :--- | :--- | :--- |
| **تقسيم العملاء** | DBSCAN Clustering | تجميع العملاء في **8 شرائح مختلفة** بناءً على سلوك الشراء. |
| **تصنيف العملاء** | Random Forest | دقة **99%** في توجيه العملاء الجدد للشرائح المناسبة. |
| **نظام التوصية** | XGBoost Classifier | دقة **93%** في توقع احتمالية شراء منتج معين. |
| **توقع الأرباح** | XGBoost Regressor | معامل تحديد **R² = 0.99** لتوقع أرباح الفروع. |
| **التنبؤ بالطلب** | Prophet & SARIMAX | توقع حجم المبيعات لـ 30 يوم قادم. |
| **تحليل المشاعر** | Logistic Regression | تحليل آراء العملاء (إيجابي، سلبي، محايد). |

### 🛠️ التقنيات المستخدمة
* **اللغات:** Python.
* **قواعد البيانات:** SQL Server, MongoDB.
* **المكتبات:** Pandas, NumPy, Scikit-learn, XGBoost, Prophet, PyODBC, PyMongo.
* **الأدوات:** Jupyter Notebooks.

### 🚀 طريقة التشغيل
1.  **إعداد قواعد البيانات:** تأكد من تشغيل خدمات SQL Server و MongoDB.
2.  **توليد البيانات:** قم بتشغيل الملف `Sql server sqhema.py` لملء قاعدة SQL ببيانات افتراضية.
3.  **نقل البيانات (ETL):** شغل الملف `RetailAnalyticsWarehouse.ipynb` لنقل البيانات إلى MongoDB.
4.  **تشغيل النماذج:** قم بتشغيل ملفات الـ Notebook الخاصة بالتحليل (مثل `Customer Segmentation.ipynb` وغيرها).

---
