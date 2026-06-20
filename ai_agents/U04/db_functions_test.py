import db_functions as db

import os

from dotenv import load_dotenv


load_dotenv()


PG_BASE_CONFIG = {
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "host": os.getenv("DB_HOST"),
    "port": int(os.getenv("DB_PORT", 5432))
}


DB_CONFIG = PG_BASE_CONFIG.copy()

DB_CONFIG["dbname"] = os.getenv("DB_NAME")

DB_NAME = os.getenv("DB_NAME")


if __name__ == "__main__":

    db.create_database(DB_NAME, PG_BASE_CONFIG)

    db.create_tables(DB_CONFIG)

    products_list = [

        ("IPH-15-BLU", "iPhone 15 - Blue", "آيفون 15 أزرق", 3999, 80, "Mobile", "آيفون موبايل من أبل مع شاشة A16"),
        ("IPH-15-PNK", "iPhone 15 - Pink", "آيفون 15 وردي", 3999, 70, "Mobile", "تصميم كلاسيكي و كاميرا محسنة"),
        ("IPH-15-PM", "iPhone 15 Pro Max - Titanium", "آيفون 15 برو ماكس تيتانيوم", 5299, 50, "Mobile", "أقوى هاتف آيفون بتصميم تيتانيوم و وزن خفيف"),
        ("IPH-14-RED", "iPhone 14 - Red", "آيفون 14 أحمر", 3399, 60, "Mobile", "موبايل قوي بسعر مناسب و شاشة Super Retina"),
        ("IPH-14-GRN", "iPhone 14 - Green", "آيفون 14 أخضر", 3399, 65, "Mobile", "آيفون جذاب مع أداء ممتاز"),

        ("SAM-S24-BLK", "Samsung Galaxy S24 - Black", "سامسونج جالاكسي S24 أسود", 3799, 90, "Mobile", "هاتف رائد بمعالج قوي و كاميرا متقدمة"),
        ("SAM-S24-WHT", "Samsung Galaxy S24 - White", "سامسونج جالاكسي S24 أبيض", 3799, 85, "Mobile", "أداء ممتاز و شاشة بجودة عالية"),

        ("SAM-A55-BLU", "Samsung Galaxy A55 - Blue", "سامسونج جالاكسي A55 أزرق", 1799, 150, "Mobile", "هاتف متوسط الفئة ببطارية قوية"),
        ("SAM-A55-GRN", "Samsung Galaxy A55 - Green", "سامسونج جالاكسي A55 أخضر", 1799, 140, "Mobile", "شاشة رائعة و كاميرا بدقة جيدة"),
    ]

    db.seed_products(DB_CONFIG, products_list)