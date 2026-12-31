import hashlib
from datetime import datetime
from io import BytesIO

import streamlit as st
from PIL import Image

from model import MODEL_DIR, load_model, predict
from report import make_report

LABELS = {'COVID19': 'COVID-19', 'NORMAL': 'Normal', 'PNEUMONIA': 'Pneumonia', 'TURBERCULOSIS': 'Tuberkulosis'}

st.set_page_config(page_title='Analisis Rontgen Dada', layout='wide')
st.markdown('<style>.block-container{max-width:1000px;padding-top:3rem}footer{visibility:hidden}</style>',
            unsafe_allow_html=True)


@st.cache_resource
def get_model():
    return load_model()


st.title('Analisis Rontgen Dada')
st.caption('Alat bantu klasifikasi, bukan pengganti diagnosis dokter.')

if not (MODEL_DIR / 'model.weights.h5').exists() or not (MODEL_DIR / 'model_info.json').exists():
    st.error('File model belum ada. Ekstrak model_web.zip ke folder "model".')
    st.stop()

model, info = get_model()
left, right = st.columns(2, gap='large')

with left:
    file = st.file_uploader('Foto rontgen (JPG atau PNG)', type=['jpg', 'jpeg', 'png'])
    patient_id = st.text_input('ID pasien (opsional)', max_chars=30)
    run = st.button('Analisis', type='primary', disabled=file is None)
    if file:
        data = file.getvalue()
        key = hashlib.md5(data).hexdigest() + patient_id     # hasil lama hilang jika input diganti
        st.image(Image.open(BytesIO(data)).convert('RGB'))

if file and run:
    probs = predict(model, data)
    ranked = sorted(((LABELS.get(c, c), float(p)) for c, p in zip(info['classes'], probs)), key=lambda r: -r[1])
    now = datetime.now()
    report = make_report(Image.open(BytesIO(data)), ranked, patient_id, file.name, now)
    st.session_state.result = {'key': key, 'ranked': ranked, 'report': report, 'time': now}

with right:
    res = st.session_state.get('result')
    if file and res and res['key'] == key:
        name, prob = res['ranked'][0]
        c1, c2 = st.columns(2)
        c1.metric('Hasil prediksi', name)
        c2.metric('Confidence score', f'{prob:.1%}')
        for n, p in res['ranked']:
            st.progress(p, text=f'{n}  {p:.1%}')
        st.download_button('Unduh laporan (PNG)', res['report'], mime='image/png',
                           file_name=f"laporan_{res['time']:%Y%m%d_%H%M%S}.png", on_click='ignore')
