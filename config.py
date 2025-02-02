import os

class Config:
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:yasasvi12@localhost:5432/faqs'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    CACHE_TYPE = 'RedisCache'
    CACHE_REDIS_URL = 'redis://localhost:6379/0'