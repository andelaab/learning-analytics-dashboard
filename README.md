# 🎓 StudentiProjekt – Learning Analytics

Ovaj projekt je izrađen kao **ispitni projekt za kolegij Analitika učenja**.

Cilj projekta je analizirati podatke o učenicima/studentima te primijeniti
**strojno učenje (Machine Learning)** i **duboko učenje (Deep Learning)** za
**predikciju uspjeha na ispitu**.

Projekt kombinira:

- analizu podataka (EDA),
- izradu modela,
- REST API backend,
- interaktivni web frontend.

---

## 🧠 Svrha projekta

Svrha projekta je:

- analizirati čimbenike koji utječu na uspjeh učenika,
- usporediti **Random Forest** i **Deep Learning** modele,
- omogućiti korisniku unos podataka i dobivanje predikcije rezultata ispita,
- vizualno prikazati rezultate analitike i modela.

Projekt je zamišljen kao **learning analytics dashboard**.

---

## 📊 Dataset

Dataset sadrži podatke o **6607 učenika** i uključuje sljedeće tipove značajki:

### Numeričke značajke

- Hours Studied (sati učenja)
- Attendance (%) (prisustvo)
- Sleep Hours (sati sna)
- Previous Scores (prethodni rezultati)
- Tutoring Sessions (instrukcije)
- Physical Activity (tjelesna aktivnost)

### Kategorijske značajke

- Motivation Level (Low / Medium / High)
- Access to Resources (Low / Medium / High)
- Parental Involvement (Low / Medium / High)
- Internet Access (Yes / No)
- Gender (Male / Female)
- Family Income
- Teacher Quality
- School Type
- Distance from Home
- Peer Influence

### Ciljna varijabla

- **Exam Score** (rezultat ispita, 0–100)

---

## 🤖 Modeli

U projektu su implementirana **dva prediktivna modela**:

### 1️⃣ Random Forest (Machine Learning)

- model temeljen na ansamblu stabala odluke
- omogućuje interpretaciju važnosti značajki (feature importance)

### 2️⃣ Deep Learning (Neural Network)

- višeslojna neuronska mreža
- bolje hvata nelinearne odnose u podacima

### Evaluacijske metrike

- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- R² (koeficijent determinacije)

---

## 📈 Funkcionalnosti aplikacije

### Dashboard

- ukupni broj učenika
- prosječan rezultat ispita
- prosječno prisustvo
- prosječan broj sati učenja
- usporedba modela (R²)

### EDA – Brojevi

- osnovne statistike dataseta
- KPI pokazatelji

### EDA – Grafovi

- distribucija rezultata ispita
- važnost značajki (Random Forest)
- korelacijska matrica (heatmap)
- odnos sati učenja i rezultata ispita

### Predikcija

- korisnik unosi podatke o učeniku
- aplikacija vraća:
  - Random Forest predikciju
  - Deep Learning predikciju
  - prosječnu / preporučenu predikciju
- vizualni prikaz rezultata (progress bar)

---

## 🚀 Pokretanje projekta

### 1️⃣ Kloniranje repozitorija

git clone
cd StudentiProjekt

### 2️⃣ Pokretanje backenda (FastAPI)

cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

Backend dokumentacija (Swagger):
http://127.0.0.1:8000/docs

### 3️⃣ Pokretanje frontenda (Vue + Vuetify)

cd frontend
npm install
npm run dev

Frontend aplikacija:
http://localhost:5173

## 🧪 Tehnologije

### Backend

- Python
- FastAPI
- scikit-learn
- TensorFlow / Keras
- pandas, numpy, matplotlib, seaborn, joblib

### Frontend

- Vue 3
- Vite (v5)
- Vuetify
- Axios

## 📸 Screenshotovi

### EDA – Analiza podataka

![EDA Dashboard](docs/screenshots/dashboard_eda.png)

### Predikcija – ML i DL

![Predikcija](docs/screenshots/dashboard_predikcija.png)
