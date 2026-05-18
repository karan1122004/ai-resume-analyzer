# AI Resume Analyzer & Job Recommendation Platform 🚀

A production-ready full-stack application that analyzes resumes using AI, calculates ATS scores against Job Descriptions, and recommends matched jobs.

## 🏗️ Architecture Stack
- **Frontend**: Streamlit + Plotly
- **Backend**: FastAPI + Python 3.10
- **Database**: MongoDB (motor async driver)
- **AI/ML**: NLP (spaCy), Semantic Search (Sentence-Transformers)
- **Deployment**: Docker, docker-compose, Kubernetes, AWS EC2, Nginx
- **CI/CD**: GitHub Actions

## 📂 Project Structure
```
project/
├── backend/                  # FastAPI Backend API
│   ├── app/                  # Main Application logic
│   │   ├── api/endpoints/    # REST API Routes
│   │   ├── core/             # Config, Security, JWT
│   │   ├── schemas/          # Pydantic validation schemas
│   │   └── services/         # ML services, DB connections
├── frontend/                 # Streamlit application
│   ├── components/           # UI Components (Sidebar, Dashboard)
│   └── utils/                # API wrappers
├── ml_model/                 # ML fine-tuning scripts
├── kubernetes/               # Complete K8s YAML deployment files
├── nginx/                    # Reverse proxy configs
├── .github/workflows/        # CI/CD action files
├── docker-compose.yml        # Docker compose for easy local setup
├── README.md                 # This file
└── requirements.txt          # Global requirements context
```

## 🚀 Quick Setup (Docker & Local)
1. Clone the repository
2. Run database & system via Docker Compose:
   ```bash
   docker-compose up -d --build
   ```
3. The platform will be exposed via Nginx:
   - Frontend app: `http://localhost:8501`
   - Backend API: `http://localhost:8000/api/v1`
   - Interactive Swagger Docs: `http://localhost:8000/docs`

## 🧰 API Endpoints Summary

### Authentication APIs:
- `POST /api/v1/auth/register` - Create new user
- `POST /api/v1/auth/login` - Login and get JWT token

### Resume APIs:
- `POST /api/v1/resume/upload` - Upload PDF and extract text/skills (requires JWT)
- `POST /api/v1/resume/ats-score` - Calculate ATS Match against a Job Description
- `GET /api/v1/resume/my-resumes` - List user uploaded resumes

### Job APIs:
- `GET /api/v1/jobs/recommend/{resume_id}` - Get related Jobs with similarity score


## ☁️ Deployment instructions (AWS & Kubernetes)
1. Apply ConfigMaps and Secrets: `kubectl apply -f kubernetes/configmap.yaml` and `secret.yaml`
2. Deploy the database: `kubectl apply -f kubernetes/deployment.yaml`
3. Configure Ingress to expose the app on your domain.

## 🧪 Testing
Unit testing can be executed inside the backend container using PyTest:
```bash
docker exec -it <backend-container-id> pytest
```
