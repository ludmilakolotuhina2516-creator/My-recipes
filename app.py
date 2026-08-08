from flask import Flask, request
from data import recipes
from soups_data import soups

app = Flask(__name__)

@app.route('/')
def menu():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body { font-family: sans-serif; padding: 20px; background-color: #f5f5f5; text-align: center; }
            .container { background: white; padding: 20px; border-radius: 15px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); margin-bottom: 20px; }
            h2 { color: #2e7d32; margin-top: 0; font-size: 24px; }
            a.btn { display: block; background-color: #43a047; color: white; padding: 15px; margin: 15px 0; text-decoration: none; border-radius: 8px; font-size: 20px; font-weight: bold; }
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Главное меню</h2>
            <a href="/marinade" class="btn">🍅 Калькулятор маринада</a>
            <a href="/salads" class="btn">🥗 Справочник салатов</a>
            <a href="/soups" class="btn">🥣 Справочник супов</a>
        </div>
    </body>
    </html>
    '''

@app.route('/marinade', methods=['GET', 'POST'])
def marinade():
    r = ""
    if request.method == 'POST':
        v = float(request.form.get('v', 1))
        veg = request.form.get('veg_type', 'cucumber')
        water, salt, vinegar, bay, pepper, allspice, dill, hr, leaves = int(v*500), int(v*30), int(v*30), max(1, int(v*1.5)), int(v*5), max(1, int(v*2)), max(1, int(v*1.5)), max(1, int(v*1)), int(v*3)
        sugar, title = (int(v*40), "помидоров") if veg == 'tomato' else (int(v*20), "огурцов")
        
        r = f'''<div style="background: #e8f5e9; padding: 15px; border-radius: 10px; margin-top: 20px; text-align: left;">
            <h3 style="margin-top: 0; color: #2e7d32;">На {v} л ({title}):</h3>
            <p>Вода: ~{water} мл | Соль: {salt} г | Сахар: {sugar} г | Уксус 9%: {vinegar} мл</p>
            <hr><h4 style="margin: 0 0 10px 0; color: #2e7d32;">Специи:</h4>
            <ul><li>Лавр: {bay} шт.</li><li>Перец: {pepper} шт.</li><li>Душистый: {allspice} шт.</li><li>Укроп: {dill} шт.</li><li>Хрен: {hr} шт.</li><li>Листья: {leaves} шт.</li></ul>
        </div>'''
    return f'''<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><style>body {{ font-family: sans-serif; padding: 20px; background-color: #f5f5f5; color: #333; }} .container {{ background: white; padding: 20px; border-radius: 15px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }} h2 {{ color: #43a047; text-align: center; margin-top: 0; }} input {{ width: 100%; padding: 15px; margin: 10px 0; box-sizing: border-box; font-size: 20px; border-radius: 8px; }} input[type=submit] {{ background-color: #43a047; color: white; border: none; font-weight: bold; }} .radio-group {{ display: flex; justify-content: space-around; font-size: 18px; background: #e8f5e9; padding: 15px; border-radius: 8px; }} a.back {{ color: #2e7d32; font-size: 18px; text-decoration: none; font-weight: bold; margin-bottom: 15px; display: inline-block; }}</style></head><body><div class="container"><a href="/" class="back">← В меню</a><h2>Калькулятор</h2><form method="POST"><div class="radio-group"><label><input type="radio" name="veg_type" value="cucumber" checked> Огурцы</label><label><input type="radio" name="veg_type" value="tomato"> Помидоры</label></div><label><b>Объем банки (л):</b></label><input type="number" step="0.1" name="v" value="1.0"><input type="submit" value="Считать"></form>{r}</div></body></html>'''

@app.route('/salads')
def salads_route():
    salads_html = "".join([f'''
    <details>
        <summary>{s["name"]}</summary>
        <div class="content">
            <p style="font-size: 18px; color: #2e7d32; margin-top: 0;"><b>Ингредиенты:</b></p>
            <ul style="font-size: 18px; padding-left: 20px; margin-top: 5px;">''' + "".join([f"<li>{item}</li>" for item in s['items']]) + f'''</ul>
            <p style="font-size: 18px; color: #2e7d32; margin-top: 15px;"><b>Пошаговый рецепт:</b></p>
            <ol style="font-size: 18px; padding-left: 20px; margin-top: 5px;">''' + "".join([f"<li>{step}</li>" for step in s.get('steps', [])]) + '''</ol>
        </div>
    </details>''' for s in recipes])
    
    return f'''<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><style>body {{ font-family: sans-serif; padding: 20px; background-color: #f5f5f5; }} .header-container {{ background: white; padding: 20px; border-radius: 15px; margin-bottom: 20px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); text-align: center; }} h2 {{ color: #43a047; margin-top: 0; }} a.back {{ color: #2e7d32; font-size: 18px; text-decoration: none; font-weight: bold; margin-bottom: 15px; display: inline-block; }} details {{ background: white; border-radius: 10px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); overflow: hidden; }} summary {{ background-color: #43a047; color: white; padding: 15px; font-size: 18px; font-weight: bold; cursor: pointer; list-style: none; }} details[open] summary {{ background-color: #2e7d32; }} .content {{ padding: 15px; text-align: left; }} summary::-webkit-details-marker {{ display: none; }}</style></head><body><div class="header-container"><a href="/" class="back">← В меню</a><h2>Топ-50 Салатов</h2></div>{salads_html}</body></html>'''

@app.route('/soups')
def soups_route():
    soups_html = "".join([f'''
    <details>
        <summary>{s["name"]}</summary>
        <div class="content">
            <p style="font-size: 18px; color: #d84315; margin-top: 0;"><b>Ингредиенты:</b></p>
            <ul style="font-size: 18px; padding-left: 20px; margin-top: 5px;">''' + "".join([f"<li>{item}</li>" for item in s['items']]) + f'''</ul>
            <p style="font-size: 18px; color: #d84315; margin-top: 15px;"><b>Пошаговый рецепт:</b></p>
            <ol style="font-size: 18px; padding-left: 20px; margin-top: 5px;">''' + "".join([f"<li>{step}</li>" for step in s['steps']]) + '''</ol>
        </div>
    </details>''' for s in soups])
    
    return f'''<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><style>body {{ font-family: sans-serif; padding: 20px; background-color: #f5f5f5; }} .header-container {{ background: white; padding: 20px; border-radius: 15px; margin-bottom: 20px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); text-align: center; }} h2 {{ color: #d84315; margin-top: 0; }} a.back {{ color: #d84315; font-size: 18px; text-decoration: none; font-weight: bold; margin-bottom: 15px; display: inline-block; }} details {{ background: white; border-radius: 10px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); overflow: hidden; }} summary {{ background-color: #ff5722; color: white; padding: 15px; font-size: 18px; font-weight: bold; cursor: pointer; list-style: none; }} details[open] summary {{ background-color: #d84315; }} .content {{ padding: 15px; text-align: left; }} summary::-webkit-details-marker {{ display: none; }}</style></head><body><div class="header-container"><a href="/" class="back">← В меню</a><h2>Справочник супов</h2></div>{soups_html}</body></html>'''

if __name__ == '__main__':
    app.run(port=5000)
