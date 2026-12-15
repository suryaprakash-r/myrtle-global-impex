# Myrtle Global Impex Pvt Ltd — Django website

This package integrates the approved Version 2 frontend into Django and applies the requested navigation order:
Home → Services → About Us → Contact → Enquire Now.

## Project structure

- `core`: Home, Services, About Us and Contact views
- `products`: Category and Product database models + Django Admin
- `enquiries`: Contact enquiry model, POST handling and Django Admin
- `templates/core`: four converted Django templates
- `static`: approved CSS, JavaScript and generated sample imagery
- `media`: destination for uploaded product images

## 1. Requirements

- Python 3.10+
- pip
- Internet connection for Bootstrap CDN and Google Fonts

## 2. Setup on Windows PowerShell

Extract the ZIP, open PowerShell in the project folder, then run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations products enquiries
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:
- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

If PowerShell blocks activation, use:
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

## 3. Add product categories

Log in to Django Admin → Products → Categories and create categories such as:
- Chocolates & Confectionery
- Biscuits & Bakery
- Dry Fruits, Nuts & Seeds
- Snacks & Savouries
- Beverages
- Instant Foods

Then add products under each category with brand, pack size, description and image.

The current approved homepage retains the existing designed category/product visuals. Database-backed product listing integration can be added next without changing the approved look.

## 4. Enquiry workflow

The Contact page now submits via POST with CSRF protection. Valid submissions are saved in the Enquiries table and visible in Django Admin → Enquiries. Required fields are name, email, product category and message.

## 5. Company information

- Myrtle Global Impex Pvt Ltd
- No. 141, Thiruporur Road, Chengalpattu, Chennai - 600 128, Tamil Nadu, India
- +91 63740 80284

The company email has not been supplied, so it is intentionally not invented or displayed as a working email address.

## 6. Before deployment

- Change `SECRET_KEY`; set `DEBUG = False`; configure `ALLOWED_HOSTS`.
- Configure production database, HTTPS, static/media hosting and backups.
- Add email delivery after the company confirms its official email/SMTP details.
- Verify map pin and all company/product/export claims.
- Replace generated placeholder food images with approved company/manufacturer photography.
- Add spam protection/rate limiting to the enquiry form.
