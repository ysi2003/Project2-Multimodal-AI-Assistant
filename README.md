#  Multimodal AI Assistant

A Multimodal AI Assistant built using **Python**, **Streamlit**, **Ollama**, and the **LLaVA Vision Language Model**.

The application allows users to upload an image, ask natural language questions about it, and receive AI-generated responses.

---

##  Features

-  Upload Images
-  AI-based Image Analysis
-  Ask Questions About Images
-  Powered by LLaVA Vision Model
-  Runs Locally using Ollama
-  Conversation History
-  Interactive Streamlit Interface

---

##  Technologies Used

- Python
- Streamlit
- Ollama
- LLaVA
- Pillow
- tempfile
- pathlib

---

##  Project Structure

```
Project2_Multimodal_AI_Assistant/
│
├── assets/
├── models/
│   └── vision_model.py
├── ui/
├── utils/
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

##  Installation

### Clone the repository

```bash
git clone <repository-url>
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate

Windows

```bash
venv\Scripts\activate
```

### Install Requirements

```bash
pip install -r requirements.txt
```

### Install Ollama

Download from

https://ollama.com

Pull the model

```bash
ollama pull llava
```

### Run

```bash
streamlit run streamlit_app.py
```

---

## 📸 Example

Upload an image

↓

Ask

> Which animal is this?

↓

AI Response

> The image shows a zebra with black and white stripes.

---

## Author

Naveen Kumar

PGDM (Finance & Analytics)

