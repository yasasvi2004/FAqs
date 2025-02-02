
# FAQ Management System
This project is a Flask-based FAQ management system with multilingual support, allowing users to manage frequently asked questions in multiple languages.


## Introduction

The FAQ Management System is designed to help users manage frequently asked questions in multiple languages. It provides a RESTful API for creating, retrieving, updating, and deleting FAQs, with support for language-specific translations.

## Features

- Multilingual Support: Manage FAQs in multiple languages.
- RESTful API: Easy-to-use API for managing FAQs.
- Caching: Uses Redis for caching to improve performance.
- Database: Utilizes PostgreSQL for data storage.
- WYSIWYG Editor: Rich text editor support for formatting answers.

## Installation

Follow these steps to set up the project on your local machine:


1.Set Up a Virtual Environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  
   ```

2.Install Dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3.Configure the Database:

   Update the `config.py` file with your PostgreSQL database credentials:

   ```python
class Config:
    
   SQLALCHEMY_DATABASE_URI = 'postgresql://username:password@localhost:5432/your_database_name'
   SQLALCHEMY_TRACK_MODIFICATIONS = False
   CACHE_TYPE = 'RedisCache'
   CACHE_REDIS_URL = 'redis://localhost:6379/0'
   ```

4.Initialize the Database:

   ```bash
   flask db init
   flask db migrate -m "Initial migration."
   flask db upgrade
   ```

5.Run the Application:

   ```bash
   python app.py
   ```

   The application will be available at `http://127.0.0.1:5000`.

## API Usage

The API provides endpoints to manage FAQs. Below are examples of how to use the API:

- Fetch FAQs in English (default):

  ```
  curl http://127.0.0.1:5000/api/faqs
  ```

- Fetch FAQs in Hindi:

  ```
  curl http://127.0.0.1:5000/api/faqs?lang=hi
  ```

- Fetch FAQs in Bengali:

  ```
  curl http://127.0.0.1:5000/api/faqs?lang=bn
  ```

- Create a New FAQ:

  ```
  curl -X POST http://127.0.0.1:5000/api/faqs -H "Content-Type: application/json" -d '{"question": "What is Flask?", "answer": "Flask is a micro web framework for Python."}'
  ```

- Update an Existing FAQ:

  ```
  curl -X PUT http://127.0.0.1:5000/api/faqs/1 -H "Content-Type: application/json" -d '{"question": "Updated question", "answer": "Updated answer"}'
  ```

- Delete an FAQ:

  ```
  curl -X DELETE http://127.0.0.1:5000/api/faqs/1
  ```





