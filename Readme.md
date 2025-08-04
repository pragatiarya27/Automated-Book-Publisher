# ✍️ AI Writing Review & Reward System

This project helps you evaluate rewritten chapters by comparing them to the original and then auto-enhancing them using a basic AI writing assistant. It computes similarity scores to give rewards based on how well your rewritten version aligns with the original.

---

## 📂 Folder Structure

```
project_directory/
│
├── main.py
├── chapter_sample.txt                 # ✅ Original text
├── chapter_sample_rewritten.txt      # ✅ Your rewritten version
├── chapter_sample_final.txt          # ✅ AI-enhanced version (auto-created)
├── reward_log.json                   # ✅ Reward scores (auto-created)
│
├── ai_writer/
│   └── reviewer.py                   # AI-enhancer logic
│
├── reward_system.py                  # Similarity scoring logic
```

---

## 🚀 How It Works

1. **Input**:

   * `chapter_sample.txt`: Original chapter
   * `chapter_sample_rewritten.txt`: Your rewritten version

2. **AI Review**:

   * The `reviewer.py` script improves your rewritten version and saves it as `chapter_sample_final.txt`.

3. **Scoring System**:

   * The `reward_system.py` compares:

     * Original vs Rewritten
     * Original vs Final (AI-enhanced)
   * It saves similarity scores in `reward_log.json`.

4. **Output**:

   * `chapter_sample_final.txt`: Enhanced version
   * `reward_log.json`: Similarity scores

---

## 🛠 Requirements

* Python 3.8 or higher
* No external libraries required

Standard libraries used:

* `os`
* `json`
* `difflib`

---

## 📥 Setup Instructions

1. Prepare your files:

   * `chapter_sample.txt`: Original text
   * `chapter_sample_rewritten.txt`: Your version

2. Ensure directory contains:

   * `ai_writer/reviewer.py`
   * `reward_system.py`

3. Run the app:

```bash
python main.py
```

---

## 📊 Sample Output (`reward_log.json`)

```json
{
    "rewritten_score": 0.67,
    "final_score": 0.81
}
```

---

## 💡 Customization

You can enhance `ai_writer/reviewer.py` to include grammar correction, storytelling polish, or tone adjustment.

---

## 🧠 Author

Created as a personal project to explore writing improvement using basic AI and text similarity scoring.
