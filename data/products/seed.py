import asyncio
import os
import uuid
import random
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from db.base import Base
from models.customer import Customer, CustomerPreference
from models.product import Product, ProductVariant, Inventory
from services.auth_service import hash_password

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://postgres:postgres@localhost:5432/nordstrom")

# ---------------------------------------------------------------------------
# Product catalogue definition
# ---------------------------------------------------------------------------

PRODUCT_CATALOGUE = [
    # ── Women / Dresses ────────────────────────────────────────────────────
    {"name": "Floral Print Wrap Dress", "brand": "1.STATE", "category": "Women", "subcategory": "Dresses", "gender": "Women", "material": "Polyester", "price": 129.00, "rating": 4.5, "colors": ["Floral Print", "Black", "Navy"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Midi Slip Dress", "brand": "Free People", "category": "Women", "subcategory": "Dresses", "gender": "Women", "material": "Satin", "price": 148.00, "rating": 4.6, "colors": ["Ivory", "Black", "Blush"], "sizes": ["XS", "S", "M", "L"]},
    {"name": "Linen Shirt Dress", "brand": "Caslon", "category": "Women", "subcategory": "Dresses", "gender": "Women", "material": "Linen", "price": 89.00, "rating": 4.3, "colors": ["White", "Sage", "Stripe"], "sizes": ["XS", "S", "M", "L", "XL", "XXL"]},
    {"name": "Ruched Bodycon Dress", "brand": "Topshop", "category": "Women", "subcategory": "Dresses", "gender": "Women", "material": "Jersey", "price": 65.00, "rating": 4.1, "colors": ["Black", "Red", "Cobalt Blue"], "sizes": ["XS", "S", "M", "L"]},
    {"name": "Pleated A-Line Midi Dress", "brand": "Ted Baker", "category": "Women", "subcategory": "Dresses", "gender": "Women", "material": "Chiffon", "price": 225.00, "rating": 4.7, "colors": ["Navy", "Dusty Rose", "Emerald"], "sizes": ["0", "2", "4", "6", "8", "10", "12"]},
    {"name": "Smocked Sundress", "brand": "BP.", "category": "Women", "subcategory": "Dresses", "gender": "Women", "material": "Cotton", "price": 49.00, "rating": 4.2, "colors": ["Yellow", "White", "Lavender"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Velvet Wrap Mini Dress", "brand": "Vince Camuto", "category": "Women", "subcategory": "Dresses", "gender": "Women", "material": "Velvet", "price": 178.00, "rating": 4.4, "colors": ["Burgundy", "Black", "Forest Green"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Knit Sweater Dress", "brand": "Halogen", "category": "Women", "subcategory": "Dresses", "gender": "Women", "material": "Wool Blend", "price": 119.00, "rating": 4.5, "colors": ["Camel", "Oatmeal", "Charcoal"], "sizes": ["XS", "S", "M", "L"]},

    # ── Women / Tops & Blouses ─────────────────────────────────────────────
    {"name": "Silk V-Neck Blouse", "brand": "Lewit", "category": "Women", "subcategory": "Tops & Blouses", "gender": "Women", "material": "Silk", "price": 248.00, "rating": 4.8, "colors": ["Ivory", "Black", "Blush Pink", "Navy"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Ruffle Front Blouse", "brand": "1.STATE", "category": "Women", "subcategory": "Tops & Blouses", "gender": "Women", "material": "Chiffon", "price": 79.00, "rating": 4.3, "colors": ["White", "Black", "Sage"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Ribbed Crop Tank", "brand": "BP.", "category": "Women", "subcategory": "Tops & Blouses", "gender": "Women", "material": "Cotton Blend", "price": 29.00, "rating": 4.0, "colors": ["Black", "White", "Gray", "Olive"], "sizes": ["XS", "S", "M", "L"]},
    {"name": "Lace-Trim Cami", "brand": "Nordstrom Collection", "category": "Women", "subcategory": "Tops & Blouses", "gender": "Women", "material": "Silk", "price": 85.00, "rating": 4.6, "colors": ["Ivory", "Black", "Blush"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Poplin Tie-Front Top", "brand": "Caslon", "category": "Women", "subcategory": "Tops & Blouses", "gender": "Women", "material": "Cotton", "price": 55.00, "rating": 4.2, "colors": ["White", "Stripe", "Red"], "sizes": ["XS", "S", "M", "L", "XL", "XXL"]},
    {"name": "Smocked Puff-Sleeve Top", "brand": "Free People", "category": "Women", "subcategory": "Tops & Blouses", "gender": "Women", "material": "Cotton Gauze", "price": 78.00, "rating": 4.4, "colors": ["Ivory", "Turquoise", "Coral"], "sizes": ["XS", "S", "M", "L"]},

    # ── Women / Jeans & Pants ──────────────────────────────────────────────
    {"name": "High-Rise Skinny Jeans", "brand": "Treasure & Bond", "category": "Women", "subcategory": "Jeans & Pants", "gender": "Women", "material": "Denim", "price": 89.00, "rating": 4.4, "colors": ["Medium Wash", "Dark Wash", "Black"], "sizes": ["24", "25", "26", "27", "28", "29", "30", "31", "32"]},
    {"name": "Wide-Leg Crop Jeans", "brand": "Topshop", "category": "Women", "subcategory": "Jeans & Pants", "gender": "Women", "material": "Denim", "price": 75.00, "rating": 4.3, "colors": ["Light Wash", "Black", "Ecru"], "sizes": ["25", "26", "27", "28", "29", "30"]},
    {"name": "High-Waist Straight Jeans", "brand": "BP.", "category": "Women", "subcategory": "Jeans & Pants", "gender": "Women", "material": "Denim", "price": 59.00, "rating": 4.1, "colors": ["Medium Wash", "Dark Wash"], "sizes": ["24", "25", "26", "27", "28", "29", "30", "31"]},
    {"name": "Pull-On Ponte Pants", "brand": "Halogen", "category": "Women", "subcategory": "Jeans & Pants", "gender": "Women", "material": "Ponte Knit", "price": 79.00, "rating": 4.5, "colors": ["Black", "Navy", "Charcoal"], "sizes": ["XS", "S", "M", "L", "XL", "XXL"]},
    {"name": "Linen Wide-Leg Trousers", "brand": "1.STATE", "category": "Women", "subcategory": "Jeans & Pants", "gender": "Women", "material": "Linen", "price": 99.00, "rating": 4.3, "colors": ["Natural", "Black", "Olive"], "sizes": ["XS", "S", "M", "L", "XL"]},

    # ── Women / Blazers & Jackets ──────────────────────────────────────────
    {"name": "Double-Breasted Blazer", "brand": "Lewit", "category": "Women", "subcategory": "Blazers & Jackets", "gender": "Women", "material": "Wool Blend", "price": 348.00, "rating": 4.8, "colors": ["Black", "Camel", "Navy"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Longline Boyfriend Blazer", "brand": "Halogen", "category": "Women", "subcategory": "Blazers & Jackets", "gender": "Women", "material": "Stretch Fabric", "price": 149.00, "rating": 4.6, "colors": ["Black", "Charcoal", "Ivory"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Quilted Moto Jacket", "brand": "Treasure & Bond", "category": "Women", "subcategory": "Blazers & Jackets", "gender": "Women", "material": "Faux Leather", "price": 119.00, "rating": 4.4, "colors": ["Black", "Brown"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Utility Field Jacket", "brand": "BP.", "category": "Women", "subcategory": "Blazers & Jackets", "gender": "Women", "material": "Cotton Twill", "price": 75.00, "rating": 4.2, "colors": ["Olive", "Khaki", "Black"], "sizes": ["XS", "S", "M", "L", "XL"]},

    # ── Women / Sweaters ───────────────────────────────────────────────────
    {"name": "Cashmere Crewneck Sweater", "brand": "Nordstrom Collection", "category": "Women", "subcategory": "Sweaters", "gender": "Women", "material": "Cashmere", "price": 279.00, "rating": 4.9, "colors": ["Camel", "Ivory", "Navy", "Charcoal", "Blush"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Ribbed Turtleneck Sweater", "brand": "Caslon", "category": "Women", "subcategory": "Sweaters", "gender": "Women", "material": "Cotton Blend", "price": 69.00, "rating": 4.4, "colors": ["Cream", "Black", "Burgundy", "Forest Green"], "sizes": ["XS", "S", "M", "L", "XL", "XXL"]},
    {"name": "Oversized Cardigan", "brand": "Free People", "category": "Women", "subcategory": "Sweaters", "gender": "Women", "material": "Acrylic Blend", "price": 118.00, "rating": 4.5, "colors": ["Oatmeal", "Rust", "Gray"], "sizes": ["XS/S", "M/L", "XL/XXL"]},
    {"name": "Open-Front Duster Cardigan", "brand": "1.STATE", "category": "Women", "subcategory": "Sweaters", "gender": "Women", "material": "Knit", "price": 89.00, "rating": 4.3, "colors": ["Ivory", "Black", "Blush"], "sizes": ["XS", "S", "M", "L", "XL"]},

    # ── Women / Activewear ─────────────────────────────────────────────────
    {"name": "High-Waist 7/8 Leggings", "brand": "Zella", "category": "Women", "subcategory": "Activewear", "gender": "Women", "material": "Nylon Blend", "price": 65.00, "rating": 4.8, "colors": ["Black", "Navy", "Heather Gray", "Olive"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Live In High-Waist Shorts", "brand": "Zella", "category": "Women", "subcategory": "Activewear", "gender": "Women", "material": "Nylon Blend", "price": 49.00, "rating": 4.7, "colors": ["Black", "Navy", "Blush", "Coral"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Longline Sports Bra", "brand": "Zella", "category": "Women", "subcategory": "Activewear", "gender": "Women", "material": "Nylon Blend", "price": 45.00, "rating": 4.6, "colors": ["Black", "White", "Dusty Rose", "Forest Green"], "sizes": ["XS", "S", "M", "L", "XL"]},
    {"name": "Zip-Up Track Jacket", "brand": "Zella", "category": "Women", "subcategory": "Activewear", "gender": "Women", "material": "Polyester Blend", "price": 79.00, "rating": 4.5, "colors": ["Black", "Charcoal", "Navy"], "sizes": ["XS", "S", "M", "L", "XL"]},

    # ── Women / Shoes ──────────────────────────────────────────────────────
    {"name": "Block Heel Mule", "brand": "Steve Madden", "category": "Women", "subcategory": "Shoes", "gender": "Women", "material": "Leather", "price": 89.00, "rating": 4.3, "colors": ["Black", "Nude", "White"], "sizes": ["6", "6.5", "7", "7.5", "8", "8.5", "9", "9.5", "10"]},
    {"name": "Pointed-Toe Pump", "brand": "Vince Camuto", "category": "Women", "subcategory": "Shoes", "gender": "Women", "material": "Leather", "price": 119.00, "rating": 4.5, "colors": ["Black", "Nude", "Red"], "sizes": ["6", "6.5", "7", "7.5", "8", "8.5", "9", "10"]},
    {"name": "Platform Espadrille Wedge", "brand": "Steve Madden", "category": "Women", "subcategory": "Shoes", "gender": "Women", "material": "Canvas", "price": 79.00, "rating": 4.2, "colors": ["Natural", "Black", "White"], "sizes": ["6", "7", "7.5", "8", "8.5", "9", "10"]},
    {"name": "Suede Ankle Boot", "brand": "Vince Camuto", "category": "Women", "subcategory": "Shoes", "gender": "Women", "material": "Suede", "price": 149.00, "rating": 4.6, "colors": ["Cognac", "Black", "Gray"], "sizes": ["6", "6.5", "7", "7.5", "8", "8.5", "9", "9.5", "10"]},
    {"name": "Slip-On Sneaker", "brand": "Cole Haan", "category": "Women", "subcategory": "Shoes", "gender": "Women", "material": "Leather", "price": 130.00, "rating": 4.7, "colors": ["White", "Black", "Tan"], "sizes": ["6", "7", "7.5", "8", "8.5", "9", "10"]},

    # ── Women / Handbags ───────────────────────────────────────────────────
    {"name": "Structured Crossbody Bag", "brand": "Kate Spade", "category": "Women", "subcategory": "Handbags", "gender": "Women", "material": "Leather", "price": 279.00, "rating": 4.7, "colors": ["Black", "Warm Beige", "Pale Pink"], "sizes": ["One Size"]},
    {"name": "Bucket Bag", "brand": "Kate Spade", "category": "Women", "subcategory": "Handbags", "gender": "Women", "material": "Pebbled Leather", "price": 348.00, "rating": 4.8, "colors": ["Black", "Cream", "Cobalt Blue"], "sizes": ["One Size"]},
    {"name": "Mini Satchel", "brand": "Kate Spade", "category": "Women", "subcategory": "Handbags", "gender": "Women", "material": "Leather", "price": 198.00, "rating": 4.5, "colors": ["Black", "Blush", "Forest Green"], "sizes": ["One Size"]},
    {"name": "Woven Tote Bag", "brand": "Treasure & Bond", "category": "Women", "subcategory": "Handbags", "gender": "Women", "material": "Woven Straw", "price": 79.00, "rating": 4.3, "colors": ["Natural", "Black", "Tan"], "sizes": ["One Size"]},

    # ── Men / Shirts ───────────────────────────────────────────────────────
    {"name": "Trim Fit Oxford Shirt", "brand": "John W. Nordstrom", "category": "Men", "subcategory": "Dress Shirts", "gender": "Men", "material": "Cotton", "price": 89.50, "rating": 4.6, "colors": ["White", "Blue", "Light Blue", "Pink"], "sizes": ["S", "M", "L", "XL", "XXL"]},
    {"name": "Slim Fit Non-Iron Dress Shirt", "brand": "John W. Nordstrom", "category": "Men", "subcategory": "Dress Shirts", "gender": "Men", "material": "Cotton", "price": 79.50, "rating": 4.5, "colors": ["White", "Blue", "Stripe", "Gray"], "sizes": ["S", "M", "L", "XL", "XXL"]},
    {"name": "Flannel Shirt", "brand": "Nordstrom Men's Shop", "category": "Men", "subcategory": "Casual Shirts", "gender": "Men", "material": "Flannel", "price": 59.00, "rating": 4.4, "colors": ["Red Plaid", "Blue Plaid", "Green Plaid", "Gray Plaid"], "sizes": ["S", "M", "L", "XL", "XXL"]},
    {"name": "Short-Sleeve Linen Shirt", "brand": "Nordstrom Men's Shop", "category": "Men", "subcategory": "Casual Shirts", "gender": "Men", "material": "Linen", "price": 69.00, "rating": 4.3, "colors": ["White", "Sky Blue", "Olive", "Tan"], "sizes": ["S", "M", "L", "XL", "XXL"]},
    {"name": "Slim Fit Polo Shirt", "brand": "BOSS", "category": "Men", "subcategory": "Casual Shirts", "gender": "Men", "material": "Pima Cotton", "price": 95.00, "rating": 4.5, "colors": ["Navy", "White", "Forest Green", "Burgundy"], "sizes": ["S", "M", "L", "XL", "XXL"]},

    # ── Men / T-Shirts ─────────────────────────────────────────────────────
    {"name": "Classic Crewneck T-Shirt", "brand": "Nordstrom Men's Shop", "category": "Men", "subcategory": "T-Shirts", "gender": "Men", "material": "Supima Cotton", "price": 29.50, "rating": 4.4, "colors": ["White", "Black", "Gray", "Navy", "Olive"], "sizes": ["XS", "S", "M", "L", "XL", "XXL"]},
    {"name": "V-Neck Slub T-Shirt", "brand": "Nordstrom Men's Shop", "category": "Men", "subcategory": "T-Shirts", "gender": "Men", "material": "Cotton", "price": 24.50, "rating": 4.2, "colors": ["White", "Black", "Navy", "Heather Gray"], "sizes": ["S", "M", "L", "XL", "XXL"]},
    {"name": "Graphic Print T-Shirt", "brand": "AllSaints", "category": "Men", "subcategory": "T-Shirts", "gender": "Men", "material": "Cotton", "price": 55.00, "rating": 4.4, "colors": ["White", "Black", "Gray"], "sizes": ["XS", "S", "M", "L", "XL", "XXL"]},

    # ── Men / Pants & Chinos ───────────────────────────────────────────────
    {"name": "Athletic Fit Chinos", "brand": "John W. Nordstrom", "category": "Men", "subcategory": "Pants & Chinos", "gender": "Men", "material": "Cotton Blend", "price": 89.50, "rating": 4.5, "colors": ["Khaki", "Navy", "Olive", "Stone"], "sizes": ["30x30", "30x32", "32x30", "32x32", "34x30", "34x32", "36x32", "38x32"]},
    {"name": "Slim Fit Trouser", "brand": "BOSS", "category": "Men", "subcategory": "Pants & Chinos", "gender": "Men", "material": "Wool Blend", "price": 198.00, "rating": 4.6, "colors": ["Charcoal", "Navy", "Black"], "sizes": ["30x30", "30x32", "32x30", "32x32", "34x30", "34x32", "36x32"]},
    {"name": "Slim Fit Jeans", "brand": "AllSaints", "category": "Men", "subcategory": "Pants & Chinos", "gender": "Men", "material": "Denim", "price": 118.00, "rating": 4.4, "colors": ["Dark Wash", "Medium Wash", "Black"], "sizes": ["28x30", "29x32", "30x30", "30x32", "31x32", "32x30", "32x32", "34x32"]},
    {"name": "Straight-Leg Cargo Pants", "brand": "Nordstrom Men's Shop", "category": "Men", "subcategory": "Pants & Chinos", "gender": "Men", "material": "Cotton", "price": 79.00, "rating": 4.2, "colors": ["Olive", "Khaki", "Black"], "sizes": ["S", "M", "L", "XL", "XXL"]},

    # ── Men / Suits & Blazers ──────────────────────────────────────────────
    {"name": "Slim Fit Suit", "brand": "John W. Nordstrom", "category": "Men", "subcategory": "Suits & Blazers", "gender": "Men", "material": "Wool", "price": 599.00, "rating": 4.8, "colors": ["Charcoal", "Navy", "Medium Gray"], "sizes": ["38S", "38R", "40S", "40R", "42S", "42R", "44R", "46R"]},
    {"name": "Trim Fit Blazer", "brand": "BOSS", "category": "Men", "subcategory": "Suits & Blazers", "gender": "Men", "material": "Wool Blend", "price": 395.00, "rating": 4.7, "colors": ["Navy", "Charcoal", "Black"], "sizes": ["38R", "40R", "42R", "44R", "46R"]},
    {"name": "Casual Sport Coat", "brand": "John W. Nordstrom", "category": "Men", "subcategory": "Suits & Blazers", "gender": "Men", "material": "Linen Blend", "price": 249.00, "rating": 4.5, "colors": ["Tan", "Navy", "Light Gray"], "sizes": ["38R", "40R", "42R", "44R", "46R"]},

    # ── Men / Outerwear ────────────────────────────────────────────────────
    {"name": "Quilted Puffer Vest", "brand": "Nordstrom Men's Shop", "category": "Men", "subcategory": "Outerwear", "gender": "Men", "material": "Nylon", "price": 99.00, "rating": 4.4, "colors": ["Navy", "Black", "Olive"], "sizes": ["S", "M", "L", "XL", "XXL"]},
    {"name": "Water-Resistant Hooded Parka", "brand": "AllSaints", "category": "Men", "subcategory": "Outerwear", "gender": "Men", "material": "Nylon", "price": 298.00, "rating": 4.6, "colors": ["Black", "Khaki", "Navy"], "sizes": ["S", "M", "L", "XL", "XXL"]},
    {"name": "Wool Blend Topcoat", "brand": "BOSS", "category": "Men", "subcategory": "Outerwear", "gender": "Men", "material": "Wool Blend", "price": 495.00, "rating": 4.8, "colors": ["Charcoal", "Camel", "Black"], "sizes": ["S", "M", "L", "XL", "XXL"]},

    # ── Men / Shoes ────────────────────────────────────────────────────────
    {"name": "Leather Oxford", "brand": "Cole Haan", "category": "Men", "subcategory": "Shoes", "gender": "Men", "material": "Leather", "price": 169.95, "rating": 4.7, "colors": ["Black", "Brown"], "sizes": ["8", "8.5", "9", "9.5", "10", "10.5", "11", "12"]},
    {"name": "Waterproof Chelsea Boot", "brand": "Cole Haan", "category": "Men", "subcategory": "Shoes", "gender": "Men", "material": "Leather", "price": 249.95, "rating": 4.8, "colors": ["Brown", "Black"], "sizes": ["8", "9", "10", "10.5", "11", "12"]},
    {"name": "Running Sneaker", "brand": "Cole Haan", "category": "Men", "subcategory": "Shoes", "gender": "Men", "material": "Mesh & Leather", "price": 130.00, "rating": 4.6, "colors": ["White/Gray", "Black/Black", "Navy/White"], "sizes": ["8", "8.5", "9", "9.5", "10", "10.5", "11", "11.5", "12"]},
    {"name": "Suede Loafer", "brand": "John W. Nordstrom", "category": "Men", "subcategory": "Shoes", "gender": "Men", "material": "Suede", "price": 139.50, "rating": 4.5, "colors": ["Tan", "Navy", "Burgundy"], "sizes": ["8", "9", "10", "11", "12"]},

    # ── Men / Accessories ──────────────────────────────────────────────────
    {"name": "Silk Tie", "brand": "John W. Nordstrom", "category": "Men", "subcategory": "Accessories", "gender": "Men", "material": "Silk", "price": 69.50, "rating": 4.6, "colors": ["Navy", "Burgundy", "Gray", "Stripe"], "sizes": ["One Size"]},
    {"name": "Leather Belt", "brand": "John W. Nordstrom", "category": "Men", "subcategory": "Accessories", "gender": "Men", "material": "Leather", "price": 89.50, "rating": 4.7, "colors": ["Black", "Brown", "Tan"], "sizes": ["32", "34", "36", "38", "40", "42"]},

    # ── Beauty ─────────────────────────────────────────────────────────────
    {"name": "Hydrating Serum", "brand": "Nordstrom Collection", "category": "Beauty", "subcategory": "Skincare", "gender": "Unisex", "material": "N/A", "price": 89.00, "rating": 4.7, "colors": ["N/A"], "sizes": ["30ml", "50ml"]},
    {"name": "Vitamin C Brightening Cream", "brand": "Nordstrom Collection", "category": "Beauty", "subcategory": "Skincare", "gender": "Unisex", "material": "N/A", "price": 65.00, "rating": 4.5, "colors": ["N/A"], "sizes": ["50ml"]},
    {"name": "Long-Wear Foundation", "brand": "Ted Baker", "category": "Beauty", "subcategory": "Makeup", "gender": "Women", "material": "N/A", "price": 48.00, "rating": 4.3, "colors": ["Porcelain", "Ivory", "Sand", "Beige", "Tan"], "sizes": ["30ml"]},
    {"name": "Volumizing Mascara", "brand": "Vince Camuto", "category": "Beauty", "subcategory": "Makeup", "gender": "Women", "material": "N/A", "price": 28.00, "rating": 4.4, "colors": ["Black", "Brown"], "sizes": ["One Size"]},
    {"name": "Signature Eau de Parfum", "brand": "Ted Baker", "category": "Beauty", "subcategory": "Fragrance", "gender": "Women", "material": "N/A", "price": 98.00, "rating": 4.6, "colors": ["N/A"], "sizes": ["50ml", "100ml"]},
    {"name": "Men's Cologne", "brand": "BOSS", "category": "Beauty", "subcategory": "Fragrance", "gender": "Men", "material": "N/A", "price": 78.00, "rating": 4.5, "colors": ["N/A"], "sizes": ["50ml", "100ml"]},
    {"name": "Moisturizing Shampoo", "brand": "Nordstrom Collection", "category": "Beauty", "subcategory": "Hair Care", "gender": "Unisex", "material": "N/A", "price": 32.00, "rating": 4.3, "colors": ["N/A"], "sizes": ["250ml", "500ml"]},

    # ── Home ───────────────────────────────────────────────────────────────
    {"name": "Organic Cotton Sheet Set", "brand": "Nordstrom Collection", "category": "Home", "subcategory": "Bedding", "gender": "Unisex", "material": "Organic Cotton", "price": 149.00, "rating": 4.8, "colors": ["White", "Gray", "Navy", "Blush"], "sizes": ["Twin", "Full", "Queen", "King"]},
    {"name": "Faux Fur Throw Blanket", "brand": "Treasure & Bond", "category": "Home", "subcategory": "Bedding", "gender": "Unisex", "material": "Faux Fur", "price": 89.00, "rating": 4.7, "colors": ["Ivory", "Gray", "Blush", "Camel"], "sizes": ["Throw", "Full/Queen"]},
    {"name": "Down Alternative Pillow Set", "brand": "Nordstrom Collection", "category": "Home", "subcategory": "Bedding", "gender": "Unisex", "material": "Microfiber", "price": 79.00, "rating": 4.5, "colors": ["White"], "sizes": ["Standard", "King"]},
    {"name": "Ceramic Vase", "brand": "Treasure & Bond", "category": "Home", "subcategory": "Decor", "gender": "Unisex", "material": "Ceramic", "price": 45.00, "rating": 4.4, "colors": ["White", "Sage", "Terracotta"], "sizes": ["Small", "Large"]},
    {"name": "Marble & Acacia Cutting Board", "brand": "Nordstrom Collection", "category": "Home", "subcategory": "Kitchen", "gender": "Unisex", "material": "Marble & Wood", "price": 59.00, "rating": 4.6, "colors": ["White/Natural"], "sizes": ["One Size"]},
    {"name": "Linen Table Runner", "brand": "Treasure & Bond", "category": "Home", "subcategory": "Decor", "gender": "Unisex", "material": "Linen", "price": 38.00, "rating": 4.3, "colors": ["Natural", "White", "Gray"], "sizes": ["14x72", "14x90"]},

    # ── Kids / Girls ───────────────────────────────────────────────────────
    {"name": "Tulle Party Dress", "brand": "Nordstrom Collection", "category": "Kids", "subcategory": "Girls", "gender": "Girls", "material": "Tulle", "price": 55.00, "rating": 4.6, "colors": ["Pink", "Purple", "Ivory"], "sizes": ["2T", "3T", "4T", "5", "6", "7", "8"]},
    {"name": "Denim Jacket", "brand": "Treasure & Bond", "category": "Kids", "subcategory": "Girls", "gender": "Girls", "material": "Denim", "price": 45.00, "rating": 4.4, "colors": ["Light Wash", "Dark Wash"], "sizes": ["2T", "3T", "4T", "5", "6", "7", "8", "10", "12"]},
    {"name": "Floral Leggings", "brand": "BP.", "category": "Kids", "subcategory": "Girls", "gender": "Girls", "material": "Cotton Blend", "price": 22.00, "rating": 4.3, "colors": ["Floral Print", "Stripe"], "sizes": ["2T", "3T", "4T", "5", "6", "7"]},

    # ── Kids / Boys ────────────────────────────────────────────────────────
    {"name": "Pull-On Jogger Pants", "brand": "Nordstrom Collection", "category": "Kids", "subcategory": "Boys", "gender": "Boys", "material": "Cotton Blend", "price": 29.00, "rating": 4.5, "colors": ["Navy", "Gray", "Black", "Olive"], "sizes": ["2T", "3T", "4T", "5", "6", "7", "8", "10", "12"]},
    {"name": "Long-Sleeve Graphic Tee", "brand": "BP.", "category": "Kids", "subcategory": "Boys", "gender": "Boys", "material": "Cotton", "price": 19.50, "rating": 4.3, "colors": ["Gray", "Navy", "White"], "sizes": ["2T", "3T", "4T", "5", "6", "7", "8"]},
    {"name": "Zip-Up Hoodie", "brand": "Nordstrom Collection", "category": "Kids", "subcategory": "Boys", "gender": "Boys", "material": "Fleece", "price": 39.00, "rating": 4.6, "colors": ["Navy", "Gray", "Red"], "sizes": ["2T", "3T", "4T", "5", "6", "7", "8", "10", "12"]},
]

# ---------------------------------------------------------------------------

async def seed_data():
    engine = create_async_engine(DATABASE_URL, echo=False)
    async_session = async_sessionmaker(engine, expire_on_commit=False)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as db:
        # ── Customers ──────────────────────────────────────────────────────
        customers = [
            Customer(email="alex.smith@example.com", hashed_password=hash_password("demo1234"), first_name="Alex", last_name="Smith"),
            Customer(email="jordan.lee@example.com", hashed_password=hash_password("demo1234"), first_name="Jordan", last_name="Lee"),
            Customer(email="sam.chen@example.com", hashed_password=hash_password("demo1234"), first_name="Sam", last_name="Chen"),
        ]
        db.add_all(customers)
        await db.flush()

        for c in customers:
            db.add(CustomerPreference(
                customer_id=c.id,
                preferred_categories=["Dresses", "Blazers & Jackets"],
                preferred_brands=["Lewit", "Nordstrom Collection"],
            ))

        # ── Products ───────────────────────────────────────────────────────
        for blueprint in PRODUCT_CATALOGUE:
            price = blueprint["price"]
            p = Product(
                name=blueprint["name"],
                description=f"{blueprint['name']} — crafted in premium {blueprint['material']} for a refined, versatile look.",
                brand=blueprint["brand"],
                category=blueprint["category"],
                subcategory=blueprint.get("subcategory", "General"),
                gender=blueprint["gender"],
                material=blueprint["material"],
                base_price=price,
                rating=blueprint["rating"],
            )
            db.add(p)
            await db.flush()

            colors = blueprint["colors"]
            sizes = blueprint["sizes"]

            # Create 2-4 variant combos (color × size sample)
            combos: list[tuple[str, str]] = []
            for color in colors:
                for size in sizes:
                    combos.append((color, size))

            # Cap at 20 variants per product to keep things sane
            selected = combos if len(combos) <= 20 else random.sample(combos, 20)

            for j, (color, size) in enumerate(selected):
                variant_price = round(price * random.uniform(0.9, 1.1), 2)
                v = ProductVariant(
                    product_id=p.id,
                    sku=f"{p.id.hex[:8]}-{j}",
                    color=color,
                    size=size,
                    price=variant_price,
                )
                db.add(v)
                await db.flush()

                db.add(Inventory(
                    variant_id=v.id,
                    quantity=random.randint(5, 60),
                    reserved_quantity=0,
                ))

        await db.commit()
        print(f"Seed complete — {len(PRODUCT_CATALOGUE)} products created!")


if __name__ == "__main__":
    asyncio.run(seed_data())
