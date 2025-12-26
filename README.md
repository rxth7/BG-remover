🖼️ AI Image Background Remover

A modern AI-powered image background remover website inspired by remove.bg, built using HTML, CSS, JavaScript, and Python (Flask).
Users can upload an image, automatically remove the background, preview the result, and download the final image — all with a clean, responsive UI.

🚀 Features

🔥 Automatic background removal after image upload

🖱️ Drag & Drop image upload

⏳ Loading animation during processing

👀 Preview container with transparent background

🔁 Hold-to-toggle Before / After preview

⬇️ Manual download button (no forced download)

🎨 Clean dark UI with modern gradients & animations

📱 Fully responsive (desktop & mobile friendly)

❌ No design changes required for future logic updates

🛠️ Tech Stack

Frontend

HTML5

CSS3 (Modern UI, gradients, animations)

JavaScript (File handling & UI logic)

Backend

Python

Flask

AI background removal library (used in app.py)

📂 Project Structure
bg3/
│
├── index.html        # Main UI
├── style.css         # Styling & layout
├── script.js         # Frontend logic
├── app.py            # Flask backend
│
├── static/
│   ├── uploads/      # Uploaded images
│   ├── results/      # Background removed images
│   └── assets/       # UI assets (icons, bg, etc.)
│
└── README.md

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/background-remover.git
cd background-remover

2️⃣ Create Virtual Environment (Recommended)
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

3️⃣ Install Dependencies
pip install flask


(Install any additional libraries used in app.py if required)

4️⃣ Run the Application
python app.py


Open your browser and visit:

http://127.0.0.1:5000

🧠 How It Works

User uploads or drags an image

Background removal starts automatically

Loading animation appears

Processed image is returned from Flask backend

Preview is shown with transparent background

User can:

Hold preview button to see original

Download final image

📌 Notes

Design is locked — only functionality should be modified

No user data is stored permanently

Works entirely on local server

📷 Screenshots

(Add screenshots here for better GitHub presentation)

📄 License

This project is for educational and personal use.
You may modify and enhance it, but give credit if reused publicly.
