# 🚨 Threat Monitoring & Alert Management System

A backend REST API built using **Django 3.7.1** and **Django REST Framework** to ingest security events, automatically generate alerts for high-severity threats, and manage alert lifecycles with secure, role-based access control.

---

## 📌 Project Overview

This project is designed to simulate a **real-world security monitoring system**. It collects threat events from multiple sources, evaluates their severity, and automatically creates alerts for critical threats. The system ensures secure access using JWT authentication and enforces permissions based on user roles.

This project demonstrates:

* Clean Django app architecture
* RESTful API design
* JWT-based authentication
* Role-based authorization
* Django signals for automated workflows

---

## 🛠️ Tech Stack

* **Python**: 3.7.x
* **Django**: 3.7.1
* **Django REST Framework**
* **JWT Authentication**: djangorestframework-simplejwt
* **Database**: SQLite (default) / PostgreSQL (optional)

---

## 📂 Project Structure

```
threat_monitoring/
│── accounts/      # User registration, authentication, roles
│── events/        # Threat event ingestion
│── alerts/        # Alert management & lifecycle
│── threat_monitoring/  # Project settings
│── manage.py
```

---

## 👤 User Roles

| Role    | Permissions                            |
| ------- | -------------------------------------- |
| Admin   | Full access, manage alerts, view users |
| Analyst | Create events, view alerts             |

> ⚠️ Users cannot self-register as Admin. All new users are registered as **Analyst** by default.

---

## 🔐 Authentication (JWT)

* Uses **SimpleJWT**
* Access Token lifetime: **5 minutes**
* Refresh Token lifetime: **24 hours**

### Token Endpoints

| Action        | Endpoint              | Method |
| ------------- | --------------------- | ------ |
| Login         | `/api/token/`         | POST   |
| Refresh Token | `/api/token/refresh/` | POST   |

---

## 🔄 Complete API Flow

### 1️⃣ Register User

**POST** `/api/register/`

```json
{
  "username": "analyst1",
  "password": "StrongPass@123",
  "email": "analyst@test.com"
}
```

---

### 2️⃣ Login

**POST** `/api/token/`

```json
{
  "username": "analyst1",
  "password": "StrongPass@123"
}
```

---

### 3️⃣ Refresh Access Token

**POST** `/api/token/refresh/`

```json
{
  "refresh": "REFRESH_TOKEN"
}
```

---

## 🛡️ Events API

### Create Event

**POST** `/api/events/`

```json
{
  "source_name": "Firewall-01",
  "event_type": "Intrusion",
  "severity": "HIGH",
  "description": "Multiple failed login attempts"
}
```

> HIGH or CRITICAL severity events automatically generate alerts.

---

## 🚨 Alerts API

### List Alerts

**GET** `/api/alerts/`

### Update Alert Status (Admin Only)

**PATCH** `/api/alerts/{id}/`

```json
{
  "status": "ACK"
}
```

Valid statuses:

* OPEN
* ACK
* RESOLVED

---

## ⚙️ Automatic Alert Creation (Signals)

* Implemented using Django `post_save` signal
* Triggered when a new Event is created
* Creates Alert if severity is HIGH or CRITICAL

This ensures alerts are generated consistently regardless of how events are created.

---

## 🔐 Security Features

* JWT-based stateless authentication
* Short-lived access tokens
* Role-based permissions using DRF
* Password hashing via Django
* Input validation using serializers

---

## 🚀 Setup Instructions

### 1️⃣ Create Virtual Environment

```bash
python -m venv myworld
```

### 2️⃣ Activate Environment

```bash
myworld\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install django==3.7.1
djangorestframework
djangorestframework-simplejwt