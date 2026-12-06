# 🌿 Nature Journal

**Discover Nature. Share Experiences. Connect with the Natural World.**

Nature Journal is a Django-based web application created to explore the beauty of nature, discover educational articles, and share experiences with a community of nature lovers.

The platform brings together nature exploration, photography, educational content, and community interaction in one place.

## ✨ Features

### 1. Home Page
- Nature-inspired homepage design
- Featured nature content
- Navigation to different sections

### 2. Nature Articles
- Browse nature-related articles
- View detailed articles
- Explore articles by category

### 3. Nature Gallery
- Explore nature photographs
- Discover forests, mountains, flowers, waterfalls, and wildlife

### 4. User Authentication
- User registration
- User login and logout
- User account management

### 5. Nature Community
- Share nature experiences and stories
- Upload community photographs
- Search stories by title, location, and author
- Filter stories by location and visit date
- Like and comment on community posts
- Save stories to a personal wishlist
- Manage personal contributions

### 6. Additional Features
- Responsive user interface
- Admin-based community post approval
- Dynamic content management
- Search and filtering functionality

## 🛠️ Technologies Used

**Frontend**
- HTML5
- CSS3
- JavaScript

**Backend**
- Python
- Django

**Database**
- MySQL

**Development Tools**
- Visual Studio Code
- Git
- GitHub

## 📁 Project Structure

```text
NatureJournal/
│
├── accounts/
├── config/
├── core/
├── journal/
├── media/
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── manage.py
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd NatureJournal
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file using `.env.example` as a reference.

Configure your Django secret key, database credentials, and other required settings.

### 6. Configure MySQL

Create the MySQL database and configure its connection details in the environment variables according to the Django settings.

### 7. Apply Migrations

```bash
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open the application:

```text
http://127.0.0.1:8000/
```

## 🎯 Project Objective

The main objective of Nature Journal is to create a digital platform that encourages people to explore nature, learn about different natural environments, and share their experiences.

It also provides practical experience in full-stack web development, database integration, user authentication, and community-based application development.

## 👩‍💻 Developer

Developed as a Python and Django portfolio project.

