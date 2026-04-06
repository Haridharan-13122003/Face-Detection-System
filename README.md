# Real-Time Face Detection System

A professional, practical web application that detects human faces in real-time streams and static images utilizing Python, OpenCV, and Flask.

## 📁 Repository Folder Structure

```
Face Detection System/
│
├── app.py                      # Main backend execution file (Flask & OpenCV logic)
├── requirements.txt            # Project dependencies
├── database.db                 # SQLite Database containing login details (auto-generated)
│
├── static/
│   ├── css/
│   │   └── style.css           # Contains all application styling and layouts
│   ├── js/
│   │   └── main.js             # General interactive client-side logic
│   ├── uploads/                # Stores incoming user-uploaded images
│   │   └── sample_test_image.png # Default image to test face detection
│   └── output/                 # Stores generated images with bounding boxes
│
└── templates/
    ├── base.html               # Main template skeleton other inherited layouts
    ├── index.html              # Home page
    ├── about.html              # Explanatory about screen
    ├── login.html              # Basic secure authentication screen
    ├── dashboard.html          # Hub for launching detection modes
    ├── webcam.html             # Video stream overlay view
    ├── upload.html             # View for uploading static images
    ├── results.html            # Output results of static upload process
    └── contact.html            # Support contact form
```

## 🚀 Setup & Execution Instructions

Follow these instructions to run the application securely on your local machine using VS Code or any standard terminal:

### 1. Prerequisites
Ensure you have **Python 3.8+** installed on your windows machine. 

### 2. Environment Setup (Optional but recommended)
It is always good practice to create a virtual environment first. Open your terminal at `d:\Face Detection System\` and run:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

### 3. Install Dependencies
Install all the necessary packages for routing and image computing using:
   ```bash
   pip install -r requirements.txt
   ```

### 4. Run the Application
Execute the following native Python command to launch the Flask development server:
   ```bash
   python app.py
   ```
   The SQLite database will be provisioned dynamically and set up with an admin account:
   - **Username**: `admin`
   - **Password**: `password`

### 5. Open Web Browser
A development server will be hosted on localhost. Visit:
   [http://127.0.0.1:5000](http://127.0.0.1:5000)

## ⚙️ How It Works

This application utilizes a structured modular approach ideal for educational or proof-of-concept deployments. 

1. **Routing and Connectivity**: The engine executes heavily over `Flask`. Pages render modular components generated from the `/templates` folder. Upon log-in, system state transfers into a managed session variable, retaining security access.
2. **Dynamic Computer Vision (`/webcam` mode)**: When the user enters the webcam page, OpenCV interfaces with system hardware (`cv2.VideoCapture`). The continuous frame loop captures RGB data and transforms it instantly into greyscale imagery matrices. 
3. **Face Model Classifiers**: Standard `haarcascade_frontalface_default.xml`, native to OpenCV, cross-references these matrices efficiently. Positive bounding shapes are localized, overlaid digitally back to an RGB image frame, and constantly served natively as `multipart/x-mixed-replace` image bursts rendering a smooth remote video feed straight to the native un-altered HTML.
4. **Static Verification Processing (`/upload` mode)**: Static mode follows standard form data parsing. `secure_filename` secures payload validity before committing natively to `/static/uploads`. OpenCV mimics step 3 on a single frozen frame, generates an altered local replica natively to `/static/output`, and outputs standard counts. 

This workflow enforces security, processing robustness, and a polished presentation.
