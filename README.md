# Django Mini Blog - Episode 4\*

![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)

## 🚀 Project Overview

Welcome to Episode 4 of our Django journey! This mini blog application demonstrates core Django concepts with a clean, modern interface built using Tailwind CSS. It's a simple yet powerful blogging platform where users can create and view posts.

## ✨ Features

- **Create Blog Posts**: Simple form to add new blog posts
- **View All Posts**: Clean, card-based layout for displaying posts
- **Responsive Design**: Mobile-friendly interface using Tailwind CSS
- **RESTful API**: JSON endpoint to fetch all posts
- **Admin Interface**: Built-in Django admin for content management

## 🛠 Tech Stack

- **Backend**: Django 4.2+
- **Frontend**: HTML5, Tailwind CSS
- **Database**: SQLite (default)
- **Deployment**: Ready for production

## 📦 Project Structure

```
django-class-3/
├── config/                      # Django project settings
│   ├── __init__.py
│   ├── settings.py             # Project settings
│   ├── urls.py                 # Root URL routing
│   ├── asgi.py                 # ASGI config
│   └── wsgi.py                 # WSGI config
├── miniblog/                   # Main app
│   ├── migrations/             # Database migrations
│   ├── templates/              # HTML templates
│   │   └── miniblog/
│   │       ├── home.html       # Blog post listing
│   │       └── create_post.html # Post creation form
│   ├── __init__.py
│   ├── admin.py               # Admin configuration
│   ├── apps.py                # App configuration
│   ├── forms.py               # Form definitions
│   ├── models.py              # Database models
│   ├── urls.py                # App URL routing
│   └── views.py               # View functions
├── manage.py                  # Django management script
└── db.sqlite3                 # SQLite database
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/django-class-3.git
   cd django-class-3
   ```

2. **Create and activate a virtual environment**

   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install django
   ```

4. **Run migrations**

   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (optional, for admin access)**

   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**

   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Homepage: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## 📚 Code Walkthrough

### Models

The `Post` model defines the structure of our blog posts:

```python
class Post(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
```

### Views

Three main views handle the application logic:

1. `home` - Displays all blog posts
2. `create_post` - Handles new post creation
3. `api_posts` - Returns posts as JSON

### URLs

URL patterns are defined in `miniblog/urls.py`:

```python
urlpatterns = [
    path("", views.home, name="home"),
    path("create/", views.create_post, name="create_post"),
    path("api/posts/", views.api_posts, name="api_posts"),
]
```

### Templates

- `home.html` - Displays all posts in a card layout
- `create_post.html` - Form for creating new posts

## 🌐 API Endpoint

Access the JSON API at `http://127.0.0.1:8000/api/posts/` to get all posts in JSON format.

## 🛠 Future Enhancements

- [ ] User authentication
- [ ] Comments system
- [ ] Post categories and tags
- [ ] Rich text editor for posts
- [ ] User profiles
- [ ] Image uploads

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

Built with ❤️ using Django and Tailwind CSS

Meet [Yaba-Shiaka](https://meet-yabashiaka.vercel.app).
