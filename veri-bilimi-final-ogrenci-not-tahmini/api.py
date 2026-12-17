from flask import Flask, request, jsonify, render_template_string
import joblib
import pandas as pd

app = Flask(__name__)
model = joblib.load('en_iyi_not_tahmin_modeli.pkl')

HTML_SAYFASI = """
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>Öğrenci Final Notu Tahmini</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f6f9; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .kart { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); width: 350px; }
        h2 { text-align: center; color: #333; margin-top: 0; }
        label { display: block; margin-top: 12px; font-weight: bold; font-size: 14px; color: #555; }
        input, select { width: 100%; padding: 8px; margin-top: 5px; border: 1px solid #ccc; border-radius: 5px; box-sizing: border-box; }
        button { width: 100%; margin-top: 20px; padding: 10px; background: #007bff; color: white; border: none; border-radius: 5px; font-size: 16px; cursor: pointer; }
        button:hover { background: #0056b3; }
        .sonuc { margin-top: 20px; padding: 12px; background: #e9f7ef; border: 1px solid #c3e6cb; border-radius: 5px; text-align: center; font-size: 18px; color: #155724; font-weight: bold; }
    </style>
</head>
<body>
    <div class="kart">
        <h2>Öğrenci Not Tahmini</h2>
        <form method="POST">
            <label>Haftalık Çalışma Saati:</label>
            <input type="number" step="0.5" name="calisma" required value="{{ request.form.calisma or '15' }}">

            <label>Devamsızlık (Gün):</label>
            <input type="number" name="devamsizlik" required value="{{ request.form.devamsizlik or '2' }}">

            <label>Vize Notu (0-100):</label>
            <input type="number" step="0.5" name="vize" required value="{{ request.form.vize or '75' }}">

            <label>Sosyo-Ekonomik Durum:</label>
            <select name="sosyo">
                <option value="0" {% if request.form.sosyo == '0' %}selected{% endif %}>Düşük</option>
                <option value="1" {% if request.form.sosyo == '1' or not request.form.sosyo %}selected{% endif %}>Orta</option>
                <option value="2" {% if request.form.sosyo == '2' %}selected{% endif %}>Yüksek</option>
            </select>

            <label>Ek Ders Alıyor Mu?</label>
            <select name="ek_ders">
                <option value="0" {% if request.form.ek_ders == '0' %}selected{% endif %}>Hayır</option>
                <option value="1" {% if request.form.ek_ders == '1' or not request.form.ek_ders %}selected{% endif %}>Evet</option>
            </select>

            <button type="submit">Final Notunu Tahmin Et</button>
        </form>

        {% if tahmin is not none %}
        <div class="sonuc">
            Tahmini Final Notu: {{ tahmin }}
        </div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def ana_sayfa():
    tahmin = None
    if request.method == 'POST':
        yeni_ogrenci = pd.DataFrame([{
            'Haftalik_Calisma_Saati': float(request.form['calisma']),
            'Devamsizlik': int(request.form['devamsizlik']),
            'Vize_Notu': float(request.form['vize']),
            'Sosyo_Ekonomik_Kod': int(request.form['sosyo']),
            'Ek_Ders_Kod': int(request.form['ek_ders'])
        }])
        ham_tahmin = float(model.predict(yeni_ogrenci)[0])
        tahmin = round(max(0.0, min(100.0, ham_tahmin)), 1)
    return render_template_string(HTML_SAYFASI, tahmin=tahmin)

@app.route('/tahmin', methods=['POST'])
def api_tahmin_et():
    veri = request.get_json()
    yeni_ogrenci = pd.DataFrame([{
        'Haftalik_Calisma_Saati': float(veri['Haftalik_Calisma_Saati']),
        'Devamsizlik': int(veri['Devamsizlik']),
        'Vize_Notu': float(veri['Vize_Notu']),
        'Sosyo_Ekonomik_Kod': int(veri['Sosyo_Ekonomik_Kod']),
        'Ek_Ders_Kod': int(veri['Ek_Ders_Kod'])
    }])
    ham_tahmin = float(model.predict(yeni_ogrenci)[0])
    tahmin = round(max(0.0, min(100.0, ham_tahmin)), 1)
    return jsonify({'tahmini_final_notu': tahmin})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
