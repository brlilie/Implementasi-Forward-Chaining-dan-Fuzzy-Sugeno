# ================= MEMBERSHIP FUNCTION TRAPEZOID =================
def trapezoid(x, a, b, c, d):
    if x <= a or x >= d:
        return 0.0
    elif a < x <= b:
        return (x - a) / (b - a)
    elif b < x <= c:
        return 1.0
    elif c < x < d:
        return (d - x) / (d - c)
    return 0.0


# ================= FUZZY SUGENO (OUTPUT CRISP) =================
def sugeno_aktivitas(umur, selisih_berat, aktivitas_harian):

    # ================= FUZZY INPUT =================
    # Umur
    muda   = trapezoid(umur, 15, 18, 30, 35)
    dewasa = trapezoid(umur, 30, 35, 50, 55)
    tua    = trapezoid(umur, 50, 55, 75, 90)

    # Tujuan berat
    turun = trapezoid(abs(selisih_berat), 1, 2, 5, 10) if selisih_berat < 0 else 0
    naik  = trapezoid(abs(selisih_berat), 1, 2, 5, 10) if selisih_berat > 0 else 0
    stabil = 1 if selisih_berat == 0 else 0

    # Aktivitas harian (PAL numeric)
    ringan = trapezoid(aktivitas_harian, 1.0, 1.1, 1.2, 1.3)
    sedang = trapezoid(aktivitas_harian, 1.3, 1.4, 1.5, 1.6)
    berat  = trapezoid(aktivitas_harian, 1.6, 1.7, 1.8, 2.0)

    # ================= RULE BASE (SUGENO) =================
    # z = rekomendasi aktivitas (menit/minggu)
    z_min   = 150   # WHO minimum
    z_mid   = 300   # WHO optimal
    z_high  = 420   # fat loss

    numerator = (
        muda   * turun * z_high +
        dewasa * turun * z_high +
        tua    * turun * z_mid +

        sedang * z_mid +
        ringan * z_min +
        berat  * z_mid +

        stabil * z_min
    )

    denominator = (
        muda * turun +
        dewasa * turun +
        tua * turun +
        sedang +
        ringan +
        berat +
        stabil
    )

    if denominator == 0:
        return z_min

    return round(numerator / denominator)


# ================= DATA UNTUK GRAFIK FUZZY =================
def generate_fuzzy_chart_data():
    x = list(range(10, 81))
    return {
        "x": x,
        "muda":   [trapezoid(i, 15, 18, 30, 35) for i in x],
        "dewasa": [trapezoid(i, 30, 35, 50, 55) for i in x],
        "tua":    [trapezoid(i, 50, 55, 75, 90) for i in x]
    }
