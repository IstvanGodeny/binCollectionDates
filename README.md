# 🗑️ Bin Collection Dates API

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 📌 Overview

A lightweight FastAPI backend that provides bin collection schedule data via a clean REST API.

It demonstrates:
- Clean API design
- Handling real-world deployment issues (cold starts)
- Client-side resilience considerations (retry logic support)

---

## 🌐 Live API & docs
### https://bincollectiondates.onrender.com/

### https://bincollectiondates.onrender.com/docs

---

## 🏗️ Tech Stack

- Python 3.12
- FastAPI
- Uvicorn
- Pydantic (data validation)
- Render (deployment)

---

## ⚙️ Features

- 📅 Retrieve upcoming bin collection dates
- 📡 RESTful API design
- ⚡ Fast response structure (JSON)
- 🌐 Deployed backend with cold start awareness
- 🔄 Designed to support retry logic on the client side

---

## 🧠 Engineering Focus

This project is intentionally backend-focused and highlights:

- Designing clear and minimal API contracts
- Structuring endpoints for real-world consumption
- Supporting unreliable infrastructure (e.g. free-tier hosting)
- Enabling client-side retry strategies

---

## 🚧 Challenges
- ⏳ Cold starts on free-tier hosting (Render)
- 📡 Delayed initial responses after inactivity
- 🔄 Ensuring API usability despite backend wake-up delays

---

## ⚙️ Installation

```bash
git clone "https://github.com/IstvanGodeny/binCollectionDates.git"
cd binCollectionDates
poetry install
```
Create your environment file:
```bash
cp .env.example .env
Start development server:
uvicorn app.main:app --reload
```

---

## 📌 API Documentation

After starting the server:
```bash
http://localhost:8000/docs
```

---

## 🔎 API Usage Examples

### Get Bins Collection /api/bins_collection/

```bash
curl -X 'GET' \
  'http://127.0.0.1:8000/api/bins_collection/' \
  -H 'accept: application/json'
```
Example Response:
```bash
{
  "Domestic Waste 140 Litre Black Bin": "Monday 6 April",
  "23L Food Waste Caddy": "Monday 30 March",
  "Organic Waste 240 Litre Brown Bin": "Monday 30 March",
  "Domestic Recycling 240 Litre Green Bin": "Monday 30 March",
  "updated_at": "2026-03-24 11:51:15"
}
```

### Update Bins Collection Dates

```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/api/bins_collection/' \
  -H 'accept: application/json' \
  -d ''
```
Example response:
```bash
{
  "updated": "Successfully updated",
  "updated at": "2026-03-24 12:28:30"
}
```