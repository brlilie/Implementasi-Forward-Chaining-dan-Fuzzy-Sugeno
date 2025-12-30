from flask import Flask, render_template, request
from rules.forward_chaining import forward_chaining
from fuzzy.fuzzy_logic import sugeno_aktivitas, generate_fuzzy_chart_data

app = Flask(__name__)

# ================= ROUTING =================
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/hitung")
def form():
    return render_template("form.html")

@app.route("/hasil", methods=["POST"])
def hasil():
    # ================= INPUT =================
    nama = request.form["nama"]
    jk = request.form["jk"]
    berat = float(request.form["berat"])
    tinggi = float(request.form["tinggi"])
    umur = float(request.form["umur"])
    target = float(request.form["target"])

    # Aktivitas fisik → faktor aktivitas (WHO)
    aktivitas_map = {
        "Jarang Aktif": 1.2,
        "Sedikit Aktif": 1.375,
        "Cukup Aktif": 1.55,
        "Sangat Aktif": 1.725,
        "Berat": 1.9
    }

    aktivitas_label = request.form["aktivitas"]
    aktivitas = aktivitas_map[aktivitas_label]

    # ================= FORWARD CHAINING =================
    # Fakta: jenis kelamin, umur, berat
    rule = forward_chaining(jk, umur, berat)

    # ================= HITUNG BMR =================
    berat_ideal = tinggi - 100  # Broca

    if rule == "rumus_laki":
        bmr = (10 * berat) + (6.25 * tinggi) - (5 * umur) + 5
    else:
        bmr = (10 * berat) + (6.25 * tinggi) - (5 * umur) - 161

    kalori_ideal = round(bmr * aktivitas)

    # ================= FUNGSI KLASIFIKASI BMI WHO =================
    def klasifikasi_bmi(bmi):
        if bmi < 18.5:
            return "Kurus (Underweight)"
        elif 18.5 <= bmi < 25:
            return "Normal"
        elif 25 <= bmi < 30:
            return "Kelebihan Berat Badan (Overweight)"
        else:
            return "Obesitas"

    # ================= HITUNG BMI =================
    tinggi_m = tinggi / 100
    bmi = round(berat / (tinggi_m ** 2), 2)
    bmi_target = round(target / (tinggi_m ** 2), 2)

    kategori_bmi = klasifikasi_bmi(bmi)
    kategori_bmi_target = klasifikasi_bmi(bmi_target)

    # ================= TARGET =================
    selisih = target - berat
    defisit_per_hari = 500             # standar aman WHO

    # Kalori target per hari
    if selisih < 0:
        kalori_target_harian = kalori_ideal - defisit_per_hari
    else:
        kalori_target_harian = kalori_ideal + defisit_per_hari

    # ================= FUZZY SUGENO =================
    aktivitas_minggu = sugeno_aktivitas(
        umur=umur,
        selisih_berat=selisih,
        aktivitas_harian=aktivitas
    )

    fuzzy_chart = generate_fuzzy_chart_data()

    # ================= EVALUASI TARGET (WHO) =================
    if target < berat_ideal - 5:
        status_target = "Target terlalu rendah dan berisiko menurut WHO."
    elif target > berat_ideal + 5:
        status_target = "Target terlalu tinggi dan tidak realistis."
    else:
        status_target = "Target sehat dan aman menurut WHO."

    # ================= OUTPUT =================
    return render_template(
        "hasil.html",
        nama=nama,
        kalori=kalori_ideal,
        kalori_target_harian = kalori_target_harian,
        bmr=round(bmr, 2),
        berat_ideal=berat_ideal,
        bmi=bmi,
        kategori_bmi=kategori_bmi,
        bmi_target=bmi_target,
        kategori_bmi_target=kategori_bmi_target,
        target=target,
        selisih=selisih,
        aktivitas_minggu=aktivitas_minggu,
        status_target=status_target,
        fuzzy_chart=fuzzy_chart
    )

if __name__ == "__main__":
    app.run(debug=True)
