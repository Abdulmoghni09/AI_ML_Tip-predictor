# Tip Prediction App 

# 1. Create project folder
mkdir AI_ML_PROJECT
cd AI_ML_PROJECT

# 2. Create backend and frontend folders
mkdir backend frontend

# 3. Create virtual environment
python3 -m venv ml_pro

# 4. Activate virtual environment
source ml_pro/bin/activate

# 5. Install required libraries
python3 -m pip install -r requirements.txt

# 6. Train and save the model
python3 train_and_save.py

# 7. Run backend (Flask API)
cd backend
python3 app.py

# Backend will run on:
# http://127.0.0.1:5000

# 8. Open a new terminal

# 9. Activate environment again
source ml_pro/bin/activate

# 10. Run frontend (Streamlit)
cd frontend
python3 -m streamlit run app.py

# Frontend will open on:
# http://localhost:8501

# Done. The application is now running.

