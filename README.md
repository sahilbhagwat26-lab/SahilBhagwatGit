🌍 AI Travel Guide
An intelligent, web-based travel planning platform that combines a dynamic destination directory with an AI-powered chatbot.
Users can discover destinations, filter options, and get real-time travel assistance — all from a single interface.

✨ Features
•	AI Chatbot — Real-time query handling and personalized travel guidance
•	Destination Directory — Detailed listings with structured, browsable data
•	Smart Recommendations — Personalized suggestions based on user interaction
•	Search & Filter — Quickly narrow destinations by category, region, or preference
•	Responsive UI — Fully mobile-friendly interface across all screen sizes
•	Scalable Backend — Modular Django architecture ready for extension

🛠 Tech Stack
•	Backend: Python, Django
•	Frontend: HTML, CSS, JavaScript
•	Database: SQLite
•	Data Format: JSON
•	Containerization: Docker

📁 Project Structure
Travel-Guide-AI/
│
├── accommodation/       # Accommodation module
├── chat/                # AI chatbot logic
├── customer/            # User-facing views
├── dummy_data/          # Sample data for development
├── guide/               # Destination guide module
├── travelling/          # Core travel logic
│
├── templates/           # HTML templates
├── static/              # CSS, JS, images
├── media/               # User-uploaded media
├── my_files/            # Miscellaneous config files
│
├── front_images.py      # Image processing utilities
├── hotel_images.py
├── place_image.py
│
├── db.sqlite3
├── manage.py
├── requirements.txt
├── Dockerfile
├── README.md
└── IMPLEMENTATION_COMPLETE.md

🚀 Getting Started
1. Clone the repository
git clone https://github.com/sahilbhagwat26-lab/SahilBhagwatGit.git
cd Travel-Guide-AI
2. Create and activate a virtual environment
# Windows
python -m venv venv
venv\Scripts\activate
# macOS / Linux
python3 -m venv venv
source venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
4. Apply migrations
python manage.py migrate
5. Run the development server
python manage.py runserver
6. Open in your browser
http://127.0.0.1:8000/

🐳 Running with Docker
docker build -t travel-guide-ai .
docker run -p 8000:8000 travel-guide-ai
📌 Key Outcomes
•	Improved user engagement through real-time AI chatbot interaction
•	Centralized destination data simplifies the end-to-end travel planning experience
•	Demonstrates practical AI integration within a full-stack Django web application
🔭 Roadmap

•	User authentication and profile management
•	Third-party API integrations (Google Maps, weather, hotel booking)
•	Advanced ML-based recommendation engine
•	Cloud deployment (AWS / Heroku / Railway)
🤝 Contributing
Contributions are welcome! Feel free to open an issue or submit a pull request.
For major changes, please open an issue first to discuss what you'd like to change.

