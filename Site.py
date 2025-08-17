import os

def create_font_page(font_name, font_class, font_family):
    return f"""
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>АО "РАСУ" - {font_name}</title>
    <style>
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
            background-color: #003366;
            color: white;
            padding: 30px 0;
            text-align: center;
            margin-bottom: 30px;
            border-bottom: 5px solid #0099cc;
        }}
        h1 {{
            margin: 0;
            font-size: 28px;
            font-family: Arial, sans-serif;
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
            color: #0099cc;
            text-decoration: none;
            font-weight: bold;
            font-family: Arial, sans-serif;
        }}
    </style>
    <link href="https://fonts.googleapis.com/css2?family=Roboto+Slab&family=Playfair+Display&family=Oswald&family=Comic+Neue&family=Courier+Prime&family=Pacifico&display=swap" rel="stylesheet">
</head>
<body>
    <div class="container">
        <header>
            <h1>АО "РАСУ" - Росатом автоматизированные системы управления</h1>
        </header>
        
        <div class="content">
            <h2>О компании</h2>
            <p>АО "РАСУ" (Росатом автоматизированные системы управления) - ведущее предприятие Госкорпорации "Росатом", специализирующееся на разработке и внедрении автоматизированных систем управления технологическими процессами для атомной отрасли.</p>
            
            <h3>Основные направления деятельности:</h3>
            <ul>
                <li>Разработка программного обеспечения для АСУ ТП</li>
                <li>Системная интеграция и внедрение решений</li>
                <li>Кибербезопасность промышленных систем</li>
                <li>Цифровизация предприятий атомной отрасли</li>
                <li>Подготовка кадров и научные исследования</li>
            </ul>
            
            <a href="index.html" class="back-link">← Вернуться на главную страницу</a>
        </div>
    </div>
</body>
</html>
"""

def generate_main_page(fonts):
    links = "\n".join(
        f'<li><a href="{font["class"]}.html" style="font-family: {font["family"]}">{font["name"]}</a></li>'
        for font in fonts
    )
    
    return f"""
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>АО "РАСУ" - Росатом автоматизированные системы управления</title>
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
            background-color: #003366;
            color: white;
            padding: 30px 0;
            text-align: center;
            margin-bottom: 30px;
            border-bottom: 5px solid #0099cc;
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
            color: #003366;
            text-decoration: none;
            border-radius: 4px;
            transition: all 0.3s;
            font-size: 18px;
            border-left: 5px solid #0099cc;
        }}
        .font-list a:hover {{
            background-color: #0099cc;
            color: white;
            transform: translateX(5px);
        }}
    </style>
    <link href="https://fonts.googleapis.com/css2?family=Roboto+Slab&family=Playfair+Display&family=Oswald&family=Comic+Neue&family=Courier+Prime&family=Pacifico&display=swap" rel="stylesheet">
</head>
<body>
    <div class="container">
        <header>
            <h1>АО "РАСУ" - Росатом автоматизированные системы управления</h1>
        </header>
        
        <div class="content">
            <h2>О компании</h2>
            <p>АО "РАСУ" (Росатом автоматизированные системы управления) - ведущее предприятие Госкорпорации "Росатом", специализирующееся на разработке и внедрении автоматизированных систем управления технологическими процессами для атомной отрасли.</p>
            
            <h3>Основные направления деятельности:</h3>
            <ul>
                <li>Разработка программного обеспечения для АСУ ТП</li>
                <li>Системная интеграция и внедрение решений</li>
                <li>Кибербезопасность промышленных систем</li>
                <li>Цифровизация предприятий атомной отрасли</li>
                <li>Подготовка кадров и научные исследования</li>
            </ul>
            
            <h3>Выберите вариант шрифта:</h3>
            <ul class="font-list">
                {links}
            </ul>
        </div>
    </div>
</body>
</html>
"""

def generate_rasu_site():
    if not os.path.exists("rasu_site"):
        os.makedirs("rasu_site")
    
    fonts = [
        {"name": "Roboto Slab", "class": "roboto-slab", "family": "'Roboto Slab', serif"},
        {"name": "Playfair Display", "class": "playfair", "family": "'Playfair Display', serif"},
        {"name": "Oswald", "class": "oswald", "family": "'Oswald', sans-serif"},
        {"name": "Comic Neue", "class": "comic", "family": "'Comic Neue', cursive"},
        {"name": "Courier Prime", "class": "courier", "family": "'Courier Prime', monospace"},
        {"name": "Pacifico", "class": "pacifico", "family": "'Pacifico', cursive"}
    ]
    
    with open("rasu_site/index.html", "w", encoding="utf-8") as file:
        file.write(generate_main_page(fonts))
    
    for font in fonts:
        with open(f"rasu_site/{font['class']}.html", "w", encoding="utf-8") as file:
            file.write(create_font_page(font["name"], font["class"], font["family"]))
    
generate_rasu_site()