# 🛒 ShopSphere – E-Commerce Website

A full-stack E-Commerce web application built using **Python, Django, HTML, CSS, Bootstrap, and JavaScript**. ShopSphere provides an easy-to-use online shopping experience where users can browse products, manage their shopping carts, create wishlists, and place orders.

## 🚀 Features

- **User Authentication** – User registration, login, logout and profile management.
- **Product Catalog** – Browse products and view detailed product information.
- **Shopping Cart** – Add, update and remove products from the cart.
- **Wishlist** – Save favorite products for later.
- **Address Management** – Add, edit and delete delivery addresses.
- **Order Management** – Place orders and view order history.
- **Checkout** – Complete the shopping checkout process.
- **Responsive Design** – User-friendly interface for desktop and mobile devices.
- **Admin Panel** – Manage products, users and orders through Django Admin.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Backend | Python, Django |
| Frontend | HTML5, CSS3, Bootstrap, JavaScript |
| Database | PostgreSQL |
| Styling | Bootstrap, Custom CSS |
| Tools | VS Code, Git, GitHub |
| Deployment | Render |

## 📁 Project Structure

```text
E-Commerce/
│
├── apps/
│   ├── accounts/
│   ├── cart/
│   ├── catalog/
│   ├── orders/
│   └── wishlist/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── media/
│   └── products/
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│   ├── accounts/
│   ├── cart/
│   ├── catalog/
│   ├── orders/
│   ├── wishlist/
│   └── base.html
│
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sanjaycodes-06/E-Commerce.git
```

### 2. Navigate to the Project Directory

```bash
cd E-Commerce
```

### 3. Create a Virtual Environment

```bash
python -m venv env
```

### 4. Activate Virtual Environment

**Windows:**

```bash
env\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

Configure PostgreSQL in a `.env` file using the values in `.env.example`.
Create the configured database before applying migrations.

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

To populate the sample catalog without creating demo user accounts:

```bash
python manage.py seed_data --catalog-only
```

To generate cover and gallery images for catalog products that do not have them:

```bash
python manage.py backfill_product_images
```

### 7. Create Superuser

```bash
python manage.py createsuperuser
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## 🔐 Environment Variables

For production deployment, configure the following environment variables:

```env
SECRET_KEY=your-secret-key
DEBUG=False
DATABASE_URL=your-database-url
```

Keep secret credentials out of your GitHub repository.

## 🌐 Deployment

The project is prepared for deployment on **Render**.

Deployment configuration:

- **Platform:** Render
- **Service Type:** Web Service
- **Runtime:** Python
- **Build Command:** Install dependencies, collect static files and run migrations.
- **Start Command:** `gunicorn config.wsgi:application`

## 📌 Future Improvements

- Payment Gateway Integration
- Product Search and Filtering
- Product Ratings and Reviews
- Order Tracking
- Email Notifications
- Sales Analytics Dashboard

## 👨‍💻 Author

**Sanjay Kumar**

- GitHub: [sanjaycodes-06](https://github.com/sanjaycodes-06)
- LinkedIn: [Sanjay Kumar](https://www.linkedin.com/in/sanjay06/)

---

⭐ If you find this project useful, feel free to explore the repository and provide feedback.

**Built with Python and Django ❤️**
