import site

COMPANY_NAME = "ООО \"ИНТЭКС\""
COMPANY_SLOGAN = "Строительство жилых и нежилых зданий"
COMPANY_INFO = """
ООО "ИНТЭКС" – ведущая строительная компания Новосибирской области, специализирующаяся на полном цикле работ: от проектирования и функций заказчика-застройщика до сдачи готовых жилых и коммерческих объектов.
"""
COMPANY_ACTIVITIES = [
    "Строительство жилых комплексов и коммерческой недвижимости",
    "Выполнение функций заказчика-застройщика и генерального подрядчика",
    "Управление строительными проектами и технический надзор",
    "Девелопмент и управление недвижимым имуществом",
    "Инженерные изыскания и проектирование"
]

FONT_OPTIONS = [
    {"name": "Noto Sans (Официальный)", "class": "intex-main", "family": "'Noto Sans', sans-serif"},
    {"name": "Roboto Slab", "class": "roboto-slab", "family": "'Roboto Slab', serif"},
    {"name": "Playfair Display", "class": "playfair", "family": "'Playfair Display', serif"},
    {"name": "Oswald", "class": "oswald", "family": "'Oswald', sans-serif"},
    {"name": "Courier Prime", "class": "courier", "family": "'Courier Prime', monospace"},
    {"name": "Pacifico (Рукописный)", "class": "pacifico", "family": "'Pacifico', cursive"}
]

def create_font_page(font_data):
    font_name = font_data["name"]
    font_class = font_data["class"]
    font_family = font_data["family"]
    
    activities_html = "\n".join(f"<li>{activity}</li>" for activity in COMPANY_ACTIVITIES)

    return f"""
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{COMPANY_NAME} - Вариант шрифта: {font_name}</title>
    <style>
        /* CSS-стили для применения выбранного шрифта ко всему тексту */
        body {{
            font-family: {font_family}; 
            line-height: 1.6;
            margin: 0;
            padding: 0;
            color: #333;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1000px;
            margin: 0 auto;
            padding: 20px;
        }}
        header {{
            background-color: #005691; /* Корпоративный синий */
            color: white;
            padding: 30px 0;
            text-align: center;
            margin-bottom: 30px;
            border-bottom: 5px solid #ff7f00; /* Строительный акцент */
        }}
        h1 {{
            margin: 0;
            font-size: 28px;
            /* Заголовок H1 также использует выбранный шрифт */
            font-family: {font_family}; 
        }}
        .content {{
            background-color: white;
            padding: 30px;
            border-radius: 5px;
            box-shadow: 0 0 15px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }}
        .back-link {{
            display: inline-block;
            margin-top: 20px;
            color: #ff7f00;
            text-decoration: none;
            font-weight: bold;
        }}
        .font-name-display {{
            color: #005691;
            font-size: 20px;
            font-weight: bold;
            margin-top: 20px;
            padding: 10px;
            border: 1px dashed #ccc;
        }}
    </style>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans&family=Roboto+Slab&family=Playfair+Display&family=Oswald&family=Courier+Prime&family=Pacifico&display=swap" rel="stylesheet">
</head>
<body>
    <div class="container">
        <header>
            <h1>{COMPANY_NAME} - {COMPANY_SLOGAN}</h1>
        </header>
        
        <div class="content">
            <h2>Информация об организации</h2>
            <div class="font-name-display">
                Текущий шрифт: {font_name}
            </div>
            <p>{COMPANY_INFO}</p>
            
            <h3>Основные направления деятельности:</h3>
            <ul>
                {activities_html}
            </ul>
            
            <a href="index.html" class="back-link">← Вернуться к выбору шрифта</a>
        </div>
    </div>
</body>
</html>
"""

def generate_main_page(fonts):
    
    links = "\n".join(
        f'<li><a href="{font["class"]}.html" style="font-family: {font["family"]};">{font["name"]}</a></li>'
        for font in fonts
    )
    
    activities_html = "\n".join(f"<li>{activity}</li>" for activity in COMPANY_ACTIVITIES)

    return f"""
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{COMPANY_NAME} - Выбор шрифтов</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            line-height: 1.6;
            margin: 0;
            padding: 0;
            color: #333;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1000px;
            margin: 0 auto;
            padding: 20px;
        }}
        header {{
            background-color: #005691; 
            color: white;
            padding: 30px 0;
            text-align: center;
            margin-bottom: 30px;
            border-bottom: 5px solid #ff7f00; 
        }}
        h1, h2, h3 {{
            font-family: Arial, sans-serif;
        }}
        .content {{
            background-color: white;
            padding: 30px;
            border-radius: 5px;
            box-shadow: 0 0 15px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }}
        .font-list {{
            list-style-type: none;
            padding: 0;
        }}
        .font-list li {{
            margin: 15px 0;
        }}
        .font-list a {{
            display: block;
            padding: 15px;
            background-color: #f0f0f0;
            color: #005691;
            text-decoration: none;
            border-radius: 4px;
            transition: all 0.3s;
            font-size: 18px;
            border-left: 5px solid #ff7f00; 
        }}
        .font-list a:hover {{
            background-color: #ff7f00;
            color: white;
            transform: translateX(5px);
        }}
    </style>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans&family=Roboto+Slab&family=Playfair+Display&family=Oswald&family=Courier+Prime&family=Pacifico&display=swap" rel="stylesheet">
</head>
<body>
    <div class="container">
        <header>
            <h1>{COMPANY_NAME} - {COMPANY_SLOGAN}</h1>
        </header>
        
        <div class="content">
            <h2>{COMPANY_NAME}</h2>
            <p>{COMPANY_INFO}</p>
            
            <h3>Основные направления деятельности:</h3>
            <ul>
                {activities_html}
            </ul>
            
            <h3>Выберите вариант шрифта для просмотра:</h3>
            <ul class="font-list">
                {links}
            </ul>
        </div>
    </div>
</body>
</html>
"""

def generate_intex_site():
    output_dir = "intex_font_variants"
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    with open(f"{output_dir}/index.html", "w", encoding="utf-8") as file:
        file.write(generate_main_page(FONT_OPTIONS))
        
    for font in FONT_OPTIONS:
        with open(f"{output_dir}/{font['class']}.html", "w", encoding="utf-8") as file:
            file.write(create_font_page(font))
            
    print(f"\n✅ Сайт для {COMPANY_NAME} успешно сгенерирован в папке: '{output_dir}/'")
    print("Откройте файл index.html в этой папке, чтобы увидеть результат.")

generate_intex_site()
