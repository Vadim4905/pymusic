# Pymusic

Website for listening to music

## Running with Docker (Recommended)

1. Copy the sample environment file:
   ```bash
   cp sample.env .env
   ```

2. Run the application:
   ```bash
   docker compose up --build
   ```
3. Apply migration
   ```bash
   docker compose exec django-web python manage.py migrate
   ```
4. create admin user
   ```bash
   docker compose exec django-web python manage.py createsuperuser
   ```

Your application will be available at http://127.0.0.1:8000.


