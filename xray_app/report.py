"""Membuat gambar laporan hasil pemeriksaan (PNG)."""
from io import BytesIO

from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H, M = 1240, 1754, 90                     # ukuran A4 150 dpi dan margin
INK, MUTED, LINE, ACCENT, TRACK = '#1B2733', '#6B7785', '#D8DEE4', '#0F5E7A', '#EDF0F3'


def font(size):
    return ImageFont.load_default(size=size)


def make_report(image, ranked, patient_id, filename, timestamp):
    """ranked: list (nama kelas, probabilitas), urut dari tertinggi."""
    page = Image.new('RGB', (W, H), 'white')
    d = ImageDraw.Draw(page)

    d.rectangle([0, 0, W, 14], fill=ACCENT)
    d.text((M, 80), 'LAPORAN HASIL ANALISIS', font=font(46), fill=INK)
    d.text((M, 142), 'Rontgen dada (chest X-ray), klasifikasi berbantuan AI', font=font(26), fill=MUTED)
    d.line([M, 200, W - M, 200], fill=LINE, width=2)

    rows = [('ID Pasien', patient_id or '-'), ('Tanggal', timestamp.strftime('%d-%m-%Y  %H:%M')),
            ('Nama berkas', filename[:60])]
    for i, (label, value) in enumerate(rows):
        d.text((M, 232 + i * 44), label, font=font(24), fill=MUTED)
        d.text((M + 220, 232 + i * 44), value, font=font(24), fill=INK)

    box = (M, 390, W - M, 1040)
    d.rectangle(box, fill='black')
    xray = ImageOps.contain(image.convert('RGB'), (box[2] - box[0], box[3] - box[1]))
    page.paste(xray, ((W - xray.width) // 2, box[1] + (box[3] - box[1] - xray.height) // 2))

    top_name, top_prob = ranked[0]
    d.text((M, 1085), 'Hasil prediksi', font=font(24), fill=MUTED)
    d.text((M, 1120), top_name, font=font(52), fill=ACCENT)
    d.text((W - M, 1085), 'Confidence score', font=font(24), fill=MUTED, anchor='ra')
    d.text((W - M, 1120), f'{top_prob:.1%}', font=font(52), fill=ACCENT, anchor='ra')
    d.line([M, 1205, W - M, 1205], fill=LINE, width=2)

    d.text((M, 1235), 'Probabilitas tiap kelas', font=font(28), fill=INK)
    for i, (name, prob) in enumerate(ranked):
        y = 1295 + i * 66
        d.text((M, y), name, font=font(24), fill=INK)
        d.rectangle([M + 260, y + 4, W - M - 140, y + 26], fill=TRACK)
        d.rectangle([M + 260, y + 4, M + 260 + prob * (W - 2 * M - 400), y + 26], fill=ACCENT)
        d.text((W - M, y), f'{prob:.1%}', font=font(24), fill=INK, anchor='ra')

    d.line([M, 1600, W - M, 1600], fill=LINE, width=2)
    d.text((M, 1625), 'Hasil ini keluaran model komputer, bukan diagnosis medis.', font=font(22), fill=MUTED)
    d.text((M, 1657), 'Interpretasi dan keputusan klinis tetap dilakukan oleh dokter.', font=font(22), fill=MUTED)

    buf = BytesIO()
    page.save(buf, format='PNG')
    return buf.getvalue()
