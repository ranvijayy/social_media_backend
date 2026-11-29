# 🌐 Clink — Social Media Platform

<p align="center">
  <img src="https://img.shields.io/badge/Django-Web%20Framework-092E20?style=for-the-badge&logo=django&logoColor=white" />
  <img src="https://img.shields.io/badge/Python-Backend-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Under%20Development-orange?style=for-the-badge" />
</p>

<p align="center">
  <b>Connect • Share • Chat • Explore</b>
</p>

---

## ✨ About Clink

**Clink** is a Django-powered social media web application where users can connect with others, share posts, interact with content, and communicate through messaging.

Built with ❤️ using Django and Python.

## 🚀 Features

| Feature | Description |
|---|---|
| 👤 Accounts | User registration and authentication |
| 🪪 Profiles | Personal user profiles |
| 📝 Posts | Create and share posts |
| 🤝 Follow System | Follow and unfollow users |
| ❤️ Likes | Like posts |
| 💬 Comments | Comment on posts |
| 🔔 Notifications | Stay updated with activities |
| ✉️ Messaging | Chat with other users |
| 📰 Feed | Explore posts from the community |

## 🛠️ Tech Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white" />
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white" />
</p>

## 📂 Project Structure

```text
Clink/
├── Clink/           # Project configuration
├── accounts/        # Accounts and profiles
├── posts/           # Posts
├── social/          # Follow system
├── interactions/    # Likes and comments
├── feed/            # User feed
├── notifications/   # Notifications
├── messaging/       # Chat system
├── core/            # Core functionality
└── manage.py
```

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/ranvijayy/social_media_backend.git
cd social_media_backend
```

### 2️⃣ Enter the Django project folder

```bash
cd "Clink 2"
```

### 3️⃣ Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4️⃣ Install Django

```bash
pip install Django
```

### 5️⃣ Apply migrations

```bash
python manage.py migrate
```

### 6️⃣ Run the server

```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** in your browser.

## 🔐 Security

This project is intended for development and learning.

Before deploying:
- Set `DEBUG = False`
- Use environment variables for secret keys
- Configure `ALLOWED_HOSTS`
- Never commit passwords or private credentials

## 🎯 Project Goal

Clink is a hands-on project to practice Django development, app architecture, user authentication, social features, and messaging.

## 📜 License

This project is licensed under the **MIT License**.

---

<p align="center">
  ⭐ If you like Clink, consider giving this repository a star!
</p>

<p align="center">
  Made with ❤️ and Django
</p>
