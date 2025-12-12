# 🥦 Snap-to-Cook: AI-Powered Smart Kitchen Assistant

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-ff4b4b)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Object%20Detection-green)
![Gemini AI](https://img.shields.io/badge/Google%20Gemini-Generative%20AI-orange)

**Snap-to-Cook** is an intelligent recipe recommendation system that bridges the gap between your fridge and your dinner table. By combining Computer Vision (YOLOv8) for ingredient detection and Generative AI (Google Gemini) for creative cooking, it ensures you never waste food again.

---

## 🚀 Features

- **📸 Visual Ingredient Detection:** Upload a photo of your fridge or pantry, and the YOLOv8 model instantly identifies ingredients (e.g., Chicken, Tomato, Onion).
- **🧠 Logic-Based Matching:** Uses a custom logic engine to find recipes from a database of 13,500+ verified dishes based on what you _actually_ have.
- **✨ Generative AI Fallback:** If no database match is found, the **Google Gemini 1.5 Flash** API acts as a professional chef to invent a custom recipe for you in seconds.
- **🌗 Modern UI:** Built with **Streamlit**, featuring a responsive dark-mode interface and dynamic recipe cards.

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **Computer Vision:** Ultralytics YOLOv8 (Fine-tuned on Food-101 & Custom Dataset)
- **GenAI:** Google Gemini 2.5 Flash API
- **Data Processing:** Pandas, OpenCV, Regex

---

## ⚙️ Installation & Setup

1.  **Clone the Repository**

    ```bash
    git clone [https://github.com/YOUR_USERNAME/SnapToCook.git](https://github.com/YOUR_USERNAME/SnapToCook.git)
    cd SnapToCook
    ```

2.  **Install Dependencies**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up API Keys**

    - Create a `.env` file in the root directory.
    - Add your Google Gemini API key:
      ```ini
      GENAI_API_KEY=your_api_key_here
      ```

4.  **Run the App**
    ```bash
    streamlit run app.py
    ```

---

## 🤝 Contributors

- **Bhumi Panchal**
- **Sudhiksha Kandavel Rajan**
