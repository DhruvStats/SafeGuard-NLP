
# 🛡️ SafeGuard-NLP: AI Medical Diagnostic & Safety Framework

**SafeGuard-NLP** is a robust, 3-tier MLOps application designed to provide preliminary medical symptom analysis while maintaining strict data auditability and safety standards. Developed by **Dhruv Arun Wagh** as part of the **ADS Safety Framework** at the **University of Naples Federico II**.



## 🚀 Key Features
* **Intelligent Symptom Mapping:** Analyzes 25+ common medical conditions with structured dosage and timing recommendations.
* **Safety Gate Integration:** Automatically assesses risk levels (**Low, Medium, High**) to prioritize critical cases like cardiac or neurological emergencies.
* **Asynchronous Data Persistence:** Utilizes the Motor driver to log every diagnostic request into **MongoDB** for real-time audit trails.
* **Robustness Verification:** Includes **Metamorphic Testing** suites to ensure NLP consistency across input variations, solving the "Oracle Problem."



## 🛠️ Tech Stack
* **Frontend:** React.js (Modern UI with Severity-based dynamic themes).
* **Backend:** FastAPI / Python 3.11 (Asynchronous logic).
* **Database:** MongoDB (NoSQL persistence).
* **Orchestration:** Docker & Docker Compose.

---

## 📦 Installation & Setup

### Prerequisites
* Docker Desktop installed and running.
* Git installed.

### Quick Start
1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/DhruvStats/SafeGuard-NLP.git](https://github.com/DhruvStats/SafeGuard-NLP.git)
    cd SafeGuard-NLP
    ```
2.  **Launch the Stack:**
    ```bash
    docker-compose up -d --build
    ```
3.  **Access the Application:**
    * **Frontend UI:** http://localhost:3000
    * **API Documentation:** http://localhost:8000/docs

---

## 🧪 Testing & MLOps Verification
To demonstrate the reliability of the NLP backend during an audit or exam, run the Metamorphic Consistency Test:

```powershell
docker-compose exec -e PYTHONPATH=. backend python -c "import requests; a=requests.post('http://localhost:8000/predict', json={'text':'fever'}).json(); b=requests.post('http://localhost:8000/predict', json={'text':'  FEVER  '}).json(); print('✅ Consistency Test Passed') if a['condition']==b['condition'] else print('❌ Failed')"
