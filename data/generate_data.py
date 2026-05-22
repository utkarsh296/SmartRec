"""
SmartRec v2 - Enhanced Data Generator
50+ products across 6 categories
"""
import pandas as pd
import numpy as np
import os, random

random.seed(42)
np.random.seed(42)

PRODUCTS = [
    # ── ELECTRONICS (14) ──────────────────────────────────────────
    {"id":1,"name":"Wireless Noise-Cancelling Headphones","category":"Electronics","price":3499,"brand":"SoundMax","description":"Premium over-ear headphones with active noise cancellation 40hr battery deep bass and foldable design for travel.","rating":4.6,"image_url":"https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400"},
    {"id":2,"name":"Smart Watch with AMOLED Display","category":"Electronics","price":9999,"brand":"TechWear","description":"Advanced smartwatch health monitoring GPS heart rate blood oxygen sleep tracking 7-day battery life.","rating":4.4,"image_url":"https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400"},
    {"id":3,"name":"Gaming Mechanical RGB Keyboard","category":"Electronics","price":4499,"brand":"GamePro","description":"Tactile mechanical switches RGB per-key lighting anti-ghosting N-key rollover for competitive gaming.","rating":4.7,"image_url":"https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=400"},
    {"id":4,"name":"True Wireless Earbuds ANC","category":"Electronics","price":2199,"brand":"AudioPod","description":"True wireless earbuds with active noise cancellation 8hr playtime IPX5 waterproof touch controls.","rating":4.3,"image_url":"https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=400"},
    {"id":5,"name":"USB-C 65W GaN Fast Charger","category":"Electronics","price":1299,"brand":"PowerUp","description":"65W GaN fast charger charges laptop phone tablet simultaneously compact foldable plug worldwide voltage.","rating":4.2,"image_url":"https://images.unsplash.com/photo-1583394838336-acd977736f90?w=400"},
    {"id":6,"name":"Portable Bluetooth Speaker 20W","category":"Electronics","price":2499,"brand":"BoomBox","description":"360-degree stereo sound 20W output IPX7 waterproof 12hr battery USB-C charging for outdoor use.","rating":4.5,"image_url":"https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400"},
    {"id":7,"name":"Laptop Stand Aluminium Adjustable","category":"Electronics","price":1799,"brand":"DeskPro","description":"Ergonomic aluminium stand 6 height levels improves posture reduces neck strain foldable portable.","rating":4.4,"image_url":"https://images.unsplash.com/photo-1593642632559-0c6d3fc62b89?w=400"},
    {"id":8,"name":"Webcam 1080p Full HD Autofocus","category":"Electronics","price":2999,"brand":"ClearView","description":"1080p 60fps webcam with autofocus noise-cancelling mic for video calls streaming work from home.","rating":4.3,"image_url":"https://images.unsplash.com/photo-1611532736597-de2d4265fba3?w=400"},
    {"id":9,"name":"Wireless Mouse Ergonomic Silent","category":"Electronics","price":899,"brand":"ClickPro","description":"Ergonomic silent wireless mouse 2.4GHz USB receiver 18 month battery 1600 DPI adjustable.","rating":4.2,"image_url":"https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=400"},
    {"id":10,"name":"Power Bank 20000mAh Fast Charge","category":"Electronics","price":1699,"brand":"JuicePack","description":"20000mAh slim power bank 22.5W fast charging dual USB-C USB-A ports LED indicator for travel.","rating":4.5,"image_url":"https://images.unsplash.com/photo-1609091839311-d5365f9ff1c5?w=400"},
    {"id":11,"name":"Smart LED Desk Lamp with USB","category":"Electronics","price":1499,"brand":"LumiBright","description":"Touch control LED desk lamp 5 brightness 3 colour temperatures USB charging port eye-care mode.","rating":4.6,"image_url":"https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400"},
    {"id":12,"name":"Graphic Tablet Drawing Pad","category":"Electronics","price":3299,"brand":"DrawMaster","description":"8x5 inch graphic tablet 8192 levels pressure sensitivity for digital art illustration photo editing.","rating":4.4,"image_url":"https://images.unsplash.com/photo-1544731612-de7f96afe55f?w=400"},
    {"id":13,"name":"Mini Projector Portable HD","category":"Electronics","price":7999,"brand":"CineMax","description":"1080p mini projector 200 ANSI lumens built-in speaker keystone correction HDMI USB for home cinema.","rating":4.2,"image_url":"https://images.unsplash.com/photo-1478720568477-152d9b164e26?w=400"},
    {"id":14,"name":"Smart Plug WiFi Voice Control","category":"Electronics","price":699,"brand":"SmartHome","description":"WiFi smart plug works with Alexa Google Home remote control scheduling energy monitoring.","rating":4.1,"image_url":"https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400"},

    # ── FASHION (10) ──────────────────────────────────────────────
    {"id":15,"name":"Men's Slim Fit Denim Jacket","category":"Fashion","price":1999,"brand":"UrbanStyle","description":"Classic slim-fit denim jacket with modern cut multiple pockets comfortable stretch fabric all-season wear.","rating":4.2,"image_url":"https://images.unsplash.com/photo-1551537482-f2075a1d41f2?w=400"},
    {"id":16,"name":"Women's Running Shoes Lightweight","category":"Fashion","price":3499,"brand":"StrideFit","description":"Ultra-lightweight running shoes cushioned midsole breathable mesh anti-slip rubber outsole for marathon training.","rating":4.6,"image_url":"https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400"},
    {"id":17,"name":"Genuine Leather Slim Wallet RFID","category":"Fashion","price":899,"brand":"CarryOn","description":"Genuine full-grain leather wallet RFID blocking 6 card slots bill compartment slim 8mm profile.","rating":4.3,"image_url":"https://images.unsplash.com/photo-1627123424574-724758594e93?w=400"},
    {"id":18,"name":"Polarized Sunglasses UV400","category":"Fashion","price":1299,"brand":"ShadePro","description":"Polarized TAC lens UV400 protection lightweight TR90 frame anti-glare for driving outdoor sports.","rating":4.2,"image_url":"https://images.unsplash.com/photo-1508296695146-257a814070b4?w=400"},
    {"id":19,"name":"Canvas Laptop Backpack 30L","category":"Fashion","price":1799,"brand":"TrekMate","description":"Durable canvas backpack fits 15.6 inch laptop USB charging port water bottle pockets padded straps.","rating":4.5,"image_url":"https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400"},
    {"id":20,"name":"Casual Linen Shirt Men Summer","category":"Fashion","price":799,"brand":"ComfortWear","description":"Breathable linen shirt regular fit perfect for summer casual occasions half sleeves multiple colours.","rating":4.0,"image_url":"https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=400"},
    {"id":21,"name":"Women's Floral Kurti Cotton","category":"Fashion","price":699,"brand":"EthnicWear","description":"Pure cotton printed kurti comfortable everyday wear machine washable available in S M L XL XXL.","rating":4.3,"image_url":"https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?w=400"},
    {"id":22,"name":"Sports Cap UV Protection","category":"Fashion","price":399,"brand":"ActiveCap","description":"Lightweight sports cap with UV protection moisture-wicking sweatband adjustable strap unisex design.","rating":4.1,"image_url":"https://images.unsplash.com/photo-1588850561407-ed78c282e89b?w=400"},
    {"id":23,"name":"Analog Watch Classic Leather Strap","category":"Fashion","price":2499,"brand":"TimePiece","description":"Classic analog watch genuine leather strap Japanese quartz movement 3ATM water resistance gift box.","rating":4.4,"image_url":"https://images.unsplash.com/photo-1524592094714-0f0654e20314?w=400"},
    {"id":24,"name":"Crossbody Bag Women Vegan Leather","category":"Fashion","price":1499,"brand":"ChicBag","description":"Vegan leather crossbody bag adjustable strap multiple compartments zipper closure casual and formal use.","rating":4.3,"image_url":"https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=400"},

    # ── BOOKS (10) ────────────────────────────────────────────────
    {"id":25,"name":"Deep Learning - Ian Goodfellow","category":"Books","price":699,"brand":"MIT Press","description":"The bible of deep learning covering neural networks backpropagation CNNs RNNs optimization and generative models.","rating":4.8,"image_url":"https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400"},
    {"id":26,"name":"Python Crash Course 3rd Edition","category":"Books","price":499,"brand":"No Starch Press","description":"Best-selling beginner Python book with hands-on projects games data visualizations and web applications.","rating":4.7,"image_url":"https://images.unsplash.com/photo-1515879218367-8466d910aaa4?w=400"},
    {"id":27,"name":"Atomic Habits - James Clear","category":"Books","price":399,"brand":"Avery","description":"Proven framework for building good habits breaking bad ones tiny changes remarkable results productivity.","rating":4.9,"image_url":"https://images.unsplash.com/photo-1535905557558-afc4877a26fc?w=400"},
    {"id":28,"name":"Clean Code - Robert C. Martin","category":"Books","price":649,"brand":"Prentice Hall","description":"Handbook of agile software craftsmanship writing clean maintainable code refactoring naming conventions.","rating":4.7,"image_url":"https://images.unsplash.com/photo-1542831371-29b0f74f9713?w=400"},
    {"id":29,"name":"The Alchemist - Paulo Coelho","category":"Books","price":299,"brand":"HarperOne","description":"International bestseller about following dreams personal legend self-discovery inspirational fiction.","rating":4.6,"image_url":"https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400"},
    {"id":30,"name":"Rich Dad Poor Dad - Kiyosaki","category":"Books","price":349,"brand":"Plata Publishing","description":"Personal finance classic about money mindset investing assets vs liabilities financial freedom.","rating":4.5,"image_url":"https://images.unsplash.com/photo-1553729459-efe14ef6055d?w=400"},
    {"id":31,"name":"The Psychology of Money","category":"Books","price":399,"brand":"Harriman House","description":"Timeless lessons on wealth greed happiness how people think about money behavioural finance.","rating":4.8,"image_url":"https://images.unsplash.com/photo-1611532736597-de2d4265fba3?w=400"},
    {"id":32,"name":"Introduction to Algorithms CLRS","category":"Books","price":899,"brand":"MIT Press","description":"The definitive algorithms textbook covering sorting searching graph algorithms dynamic programming.","rating":4.7,"image_url":"https://images.unsplash.com/photo-1532012197267-da84d127e765?w=400"},
    {"id":33,"name":"Zero to One - Peter Thiel","category":"Books","price":349,"brand":"Currency","description":"Notes on startups how to build the future monopoly secrets contrarian thinking entrepreneurship.","rating":4.4,"image_url":"https://images.unsplash.com/photo-1589829085413-56de8ae18c73?w=400"},
    {"id":34,"name":"The Pragmatic Programmer","category":"Books","price":599,"brand":"Addison-Wesley","description":"Classic software engineering book career development coding practices tools tips for programmers.","rating":4.6,"image_url":"https://images.unsplash.com/photo-1587620962725-abab7fe55159?w=400"},

    # ── HOME & KITCHEN (8) ────────────────────────────────────────
    {"id":35,"name":"Air Fryer Digital 5L XXL","category":"Home & Kitchen","price":5999,"brand":"CrispMaster","description":"Large 5L digital air fryer 8 preset modes 360 rapid air technology non-stick basket easy clean.","rating":4.5,"image_url":"https://images.unsplash.com/photo-1585515320310-259814833e62?w=400"},
    {"id":36,"name":"Stainless Steel Bottle 1L Insulated","category":"Home & Kitchen","price":799,"brand":"HydroFlow","description":"Double-wall vacuum insulated keeps cold 24hr hot 12hr BPA-free leak-proof wide mouth 1 litre.","rating":4.5,"image_url":"https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=400"},
    {"id":37,"name":"Coffee Maker Drip 12 Cup Programmable","category":"Home & Kitchen","price":3299,"brand":"BrewMaster","description":"Programmable drip coffee maker 12-cup thermal carafe 24hr timer pause and pour keep warm plate.","rating":4.3,"image_url":"https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=400"},
    {"id":38,"name":"Bamboo Cutting Board Set 3pc","category":"Home & Kitchen","price":1199,"brand":"KitchenPro","description":"Eco-friendly bamboo boards 3 sizes juice groove handles antimicrobial surface dishwasher safe set.","rating":4.4,"image_url":"https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=400"},
    {"id":39,"name":"Non-Stick Cookware Set 5pc","category":"Home & Kitchen","price":2999,"brand":"ChefCraft","description":"5-piece hard-anodized non-stick cookware set induction compatible glass lids PFOA-free coating.","rating":4.3,"image_url":"https://images.unsplash.com/photo-1584990347449-39ce8f34bcb4?w=400"},
    {"id":40,"name":"Electric Kettle 1.5L Fast Boil","category":"Home & Kitchen","price":999,"brand":"QuickBoil","description":"1.5L stainless steel electric kettle boils in 3 minutes auto shut-off 360 cordless base.","rating":4.4,"image_url":"https://images.unsplash.com/photo-1593796777867-1f8d15f31e7e?w=400"},
    {"id":41,"name":"Robot Vacuum Cleaner Auto","category":"Home & Kitchen","price":8999,"brand":"CleanBot","description":"Smart robot vacuum auto mapping scheduling 2000Pa suction works on carpet hard floors app control.","rating":4.2,"image_url":"https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400"},
    {"id":42,"name":"Spice Rack Organiser 16 Jars","category":"Home & Kitchen","price":699,"brand":"OrganiseIt","description":"16-jar rotating spice rack stainless steel lids airtight glass jars labels included kitchen organiser.","rating":4.3,"image_url":"https://images.unsplash.com/photo-1505373877841-8d25f7d46678?w=400"},

    # ── SPORTS (8) ────────────────────────────────────────────────
    {"id":43,"name":"Yoga Mat Premium Non-Slip 6mm","category":"Sports","price":999,"brand":"FlexFit","description":"Premium TPE yoga mat 6mm thick alignment lines non-slip both sides carrying strap sweat-resistant.","rating":4.5,"image_url":"https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400"},
    {"id":44,"name":"Resistance Bands Set 5 Levels","category":"Sports","price":799,"brand":"PowerBand","description":"Set of 5 resistance bands latex free 10-50lb tension home gym workout full body training.","rating":4.4,"image_url":"https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=400"},
    {"id":45,"name":"Adjustable Dumbbell 20kg Pair","category":"Sports","price":5999,"brand":"IronMax","description":"Adjustable dumbbell set 2-20kg quick-select dial replaces 15 dumbbells compact space-saving design.","rating":4.6,"image_url":"https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=400"},
    {"id":46,"name":"Protein Shaker Bottle 700ml","category":"Sports","price":399,"brand":"FitShake","description":"Leak-proof BPA-free shaker bottle stainless mixing ball measurement markings flip top lid 700ml.","rating":4.2,"image_url":"https://images.unsplash.com/photo-1594737625785-a6cbdabd333c?w=400"},
    {"id":47,"name":"Jump Rope Speed Cable Adjustable","category":"Sports","price":499,"brand":"SkipPro","description":"Ball-bearing speed jump rope adjustable length aluminium handles for HIIT boxing cardio fitness.","rating":4.3,"image_url":"https://images.unsplash.com/photo-1434596922112-19c563067271?w=400"},
    {"id":48,"name":"Gym Gloves Weight Lifting","category":"Sports","price":599,"brand":"GripMax","description":"Weight lifting gloves padded palm wrist support anti-slip grip for gym bodybuilding powerlifting.","rating":4.2,"image_url":"https://images.unsplash.com/photo-1517438476312-10d79c077509?w=400"},
    {"id":49,"name":"Foam Roller Deep Tissue Massage","category":"Sports","price":899,"brand":"RollOut","description":"High-density EVA foam roller for deep tissue muscle recovery post-workout stretching myofascial release.","rating":4.4,"image_url":"https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400"},
    {"id":50,"name":"Smart Fitness Band Activity Tracker","category":"Sports","price":1999,"brand":"FitTrack","description":"Fitness band steps calories heart rate sleep tracker 7-day battery IP68 waterproof smartphone notifications.","rating":4.3,"image_url":"https://images.unsplash.com/photo-1575311373937-040b8e1fd5b6?w=400"},

    # ── BEAUTY (8) ────────────────────────────────────────────────
    {"id":51,"name":"Vitamin C Face Serum 30ml","category":"Beauty","price":1299,"brand":"GlowUp","description":"10% Vitamin C with hyaluronic acid niacinamide brightening anti-aging reduces dark spots radiant skin.","rating":4.5,"image_url":"https://images.unsplash.com/photo-1556228578-0d85b1a4d571?w=400"},
    {"id":52,"name":"Sunscreen SPF 50+ PA+++ 100ml","category":"Beauty","price":699,"brand":"SkinShield","description":"Lightweight non-greasy sunscreen SPF50 broad spectrum UVA UVB protection for all skin types daily use.","rating":4.5,"image_url":"https://images.unsplash.com/photo-1556228720-195a672e8a03?w=400"},
    {"id":53,"name":"Ionic Hair Dryer 2200W Professional","category":"Beauty","price":2499,"brand":"BlowPro","description":"2200W ionic hair dryer reduces frizz 3 heat 2 speed settings cold shot diffuser concentrator attachments.","rating":4.4,"image_url":"https://images.unsplash.com/photo-1522338242992-e1a54906a8da?w=400"},
    {"id":54,"name":"Face Moisturiser Aloe Vera Gel 200ml","category":"Beauty","price":499,"brand":"NaturCare","description":"Lightweight gel moisturiser pure aloe vera cucumber hyaluronic acid non-comedogenic all skin types.","rating":4.3,"image_url":"https://images.unsplash.com/photo-1571781926291-c477ebfd024b?w=400"},
    {"id":55,"name":"Lip Balm Set SPF15 Pack of 5","category":"Beauty","price":299,"brand":"LipCare","description":"Moisturising SPF15 lip balm set 5 flavours shea butter vitamin E long-lasting hydration chapped lips.","rating":4.2,"image_url":"https://images.unsplash.com/photo-1583241475880-083f84372725?w=400"},
    {"id":56,"name":"Face Wash Salicylic Acid 100ml","category":"Beauty","price":399,"brand":"ClearSkin","description":"Salicylic acid 2% face wash removes excess oil unclogs pores prevents acne gentle daily cleanser.","rating":4.4,"image_url":"https://images.unsplash.com/photo-1556228453-efd6c1ff04f6?w=400"},
    {"id":57,"name":"Under Eye Cream Dark Circles 15ml","category":"Beauty","price":599,"brand":"EyeRevive","description":"Under eye cream reduces dark circles puffiness fine lines retinol peptides caffeine brightening formula.","rating":4.1,"image_url":"https://images.unsplash.com/photo-1598440947619-2c35fc9aa908?w=400"},
    {"id":58,"name":"Hair Serum Frizz Control 100ml","category":"Beauty","price":449,"brand":"SilkShine","description":"Argan oil hair serum controls frizz adds shine heat protection non-greasy formula for all hair types.","rating":4.3,"image_url":"https://images.unsplash.com/photo-1522338140262-f46f5913618a?w=400"},
]

USERS = [
    {"id":1,"name":"Rahul Sharma","age":22,"budget":"low","preferred_categories":"Books,Electronics"},
    {"id":2,"name":"Priya Singh","age":25,"budget":"medium","preferred_categories":"Beauty,Fashion"},
    {"id":3,"name":"Amit Kumar","age":30,"budget":"high","preferred_categories":"Electronics,Sports"},
    {"id":4,"name":"Sneha Gupta","age":21,"budget":"low","preferred_categories":"Books,Beauty"},
    {"id":5,"name":"Vikram Patel","age":28,"budget":"medium","preferred_categories":"Sports,Electronics"},
    {"id":6,"name":"Tanmay Singh","age":22,"budget":"low","preferred_categories":"Books,Electronics"},
    {"id":7,"name":"Ananya Rao","age":26,"budget":"high","preferred_categories":"Fashion,Beauty"},
    {"id":8,"name":"Ravi Verma","age":35,"budget":"high","preferred_categories":"Home & Kitchen,Electronics"},
    {"id":9,"name":"Meera Joshi","age":23,"budget":"low","preferred_categories":"Beauty,Fashion"},
    {"id":10,"name":"Arjun Nair","age":29,"budget":"medium","preferred_categories":"Sports,Home & Kitchen"},
]

def generate_data(out_dir="data/raw"):
    os.makedirs(out_dir, exist_ok=True)

    # ratings
    ratings = []
    for user in USERS:
        prefs = user["preferred_categories"].split(",")
        preferred = [p for p in PRODUCTS if any(c.strip() in p["category"] for c in prefs)]
        others = [p for p in PRODUCTS if p not in preferred]
        sample_pref = random.sample(preferred, min(len(preferred), 12))
        sample_other = random.sample(others, min(len(others), 6))
        for p in sample_pref:
            r = min(5.0, max(1.0, round(p["rating"] + random.uniform(-0.4, 0.5), 1)))
            ratings.append({"user_id": user["id"], "product_id": p["id"], "rating": r})
        for p in sample_other:
            r = min(5.0, max(1.0, round(p["rating"] + random.uniform(-1.0, 0.3), 1)))
            ratings.append({"user_id": user["id"], "product_id": p["id"], "rating": r})

    pd.DataFrame(PRODUCTS).to_csv(f"{out_dir}/products.csv", index=False)
    pd.DataFrame(USERS).to_csv(f"{out_dir}/users.csv", index=False)
    pd.DataFrame(ratings).to_csv(f"{out_dir}/ratings.csv", index=False)
    print(f"[✓] {len(PRODUCTS)} products | {len(USERS)} users | {len(ratings)} ratings generated")

if __name__ == "__main__":
    generate_data()
