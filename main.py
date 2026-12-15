import os
from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

basedir = os.path.abspath(os.path.dirname(__file__))
modelPath = os.path.join(basedir, 'model', 'modelKBD-regresi.pkl')

# Memuat model
try:
    RGSModel = joblib.load(modelPath)
    print("Model Regresi berhasil dimuat")
except Exception as e:
    print(f"Gagal memuat model: {e}")
    RGSModel = None


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        reqData = request.get_json()

        data = reqData['features']

        input_array = np.array(data, dtype=float).reshape(1, -1)

        hasil = RGSModel.predict(input_array)

        # Mengambil nilai prediksi
        hasilPrediksi = float(np.asarray(hasil).flatten()[0])

        return jsonify({
            'status': 'success',
            'prediction': round(hasilPrediksi, 4)
        })

    except Exception as e:
        import traceback
        traceback.print_exc()

        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)