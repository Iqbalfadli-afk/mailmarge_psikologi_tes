import time
import urllib.parse
import pandas as pd
import sib_api_v3_sdk
from sib_api_v3_sdk.rest import ApiException

# ==========================================
# KONFIGURASI BREVO
# ==========================================
BREVO_API_KEY = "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"

SENDER_EMAIL = "panitia@puspsitni.net"
SENDER_NAME = "Pusat Psikologi TNI"

# Membaca file Excel dan langsung memilih Sheet 1
FILE_EXCEL = "KIRIM EMAIL .3.xlsx"

# Konfigurasi WhatsApp Panitia
NO_WA = "6287864843957"  # Ganti dengan nomor WhatsApp panitia (gunakan format 62)
PESAN_WA = "Saya sudah menerima hasil dan sertifikat psikotes"
LINK_WA = f"https://wa.me/{NO_WA}?text={urllib.parse.quote(PESAN_WA)}"

# Konfigurasi Klien Brevo
configuration = sib_api_v3_sdk.Configuration()
configuration.api_key["api-key"] = BREVO_API_KEY
api_instance = sib_api_v3_sdk.TransactionalEmailsApi(
    sib_api_v3_sdk.ApiClient(configuration)
)


def buat_html_pesan(nama, kode_akses):
    link_portal = "https://sertifikat.tryout.cat/"
    return f"""
    <html>
    <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
        <p>Kepada Yth Peserta Psikotes <em>Online-Realtime</em> Puspsi TNI,</p>
        
        <p><strong>{nama}</strong></p>
        
        <p>Kami ucapkan terimakasih dan apresiasi yang tinggi kepada anda atas kesediaannya untuk ikut bergabung dalam kegiatan <strong>Cetak rekor MURI psikotes secara daring terbanyak dalam satu hari bersama Pusat Psikologi TNI (PUSPSI TNI)</strong>.</p>
        
        <p>Agar anda bisa melihat hasil psikotes dan sertifikat tersebut, berikut ini hal-hal yang perlu anda perhatikan:</p>
        <ol>
            <li>Masukkan kode akses yang anda dapat pada saat ujian ke dalam link: <a href="{link_portal}" style="font-weight: bold; color: #0056b3;">{link_portal}</a></li>
            <li>Selanjutnya anda bisa mendownload hasil dan sertifikat tersebut.</li>
        </ol>

        <p><strong>Kode Akses Anda:</strong> <span style="font-size: 18px; font-weight: bold; color: #d9534f;">{kode_akses}</span></p>
        
        <br>
        <div style="background-color: #f8f9fa; border-left: 4px solid #25D366; padding: 12px; margin: 15px 0;">
            <p style="margin: 0; font-weight: bold; color: #128C7E;">Catatan Penting:</p>
            <p style="margin: 5px 0 10px 0;">Apabila sudah menerima email ini, silakan konfirmasi dengan mengklik tombol WhatsApp di bawah ini untuk mengirimkan pesan konfirmasi:</p>
            
            <p style="text-align: center; margin: 15px 0;">
                <a href="{LINK_WA}" target="_blank" style="background-color: #25D366; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; font-weight: bold; display: inline-block;">
                    💬 Konfirmasi via WhatsApp
                </a>
            </p>
            
            <p style="margin: 0; font-size: 13px; color: #666;">Atau klik tautan berikut: <a href="{LINK_WA}" style="color: #075e54;">{LINK_WA}</a></p>
            <p style="text-align: center; font-size: 15px; font-weight: bold; margin-top: 10px; color: #333;">Pesan Otomatis: “{PESAN_WA}”</p>
        </div>
        
        <p>Demikian kami sampaikan terimakasih atas perhatiannya.</p>
        <p>Hormat kami,</p>
        <br>
        <p><strong>Panitia</strong></p>
    </body>
    </html>
    """


def main():
    # Membaca Sheet pertama dari file excel
    df = pd.read_excel(FILE_EXCEL, sheet_name=0)
    print(
        f"Mulai mengirim email hasil & sertifikat ke {len(df)} peserta dari"
        " Sheet 1 via Brevo...\n"
    )

    for index, row in df.iterrows():
        email = str(row["EMAIL"]).strip()
        nama = str(row["NAMA"]).strip()
        kode_akses = str(row["KODE AKSES"]).strip()

        pesan_html = buat_html_pesan(nama, kode_akses)

        # Konfigurasi payload email untuk Brevo
        send_smtp_email = sib_api_v3_sdk.SendSmtpEmail(
            to=[{"email": email, "name": nama}],
            sender={"name": SENDER_NAME, "email": SENDER_EMAIL},
            subject=f"Pengumuman Hasil & Sertifikat Psikotes Online Puspsi TNI - {nama}",
            html_content=pesan_html,
        )

        try:
            api_instance.send_transac_email(send_smtp_email)
            print(f"[{index+1}/{len(df)}] SUCCESS -> {email} ({nama})")
        except ApiException as e:
            print(f"[{index+1}/{len(df)}] ERROR -> {email}: {e}")

        # Jeda waktu pengiriman agar aman dari pembatasan rate limit
        time.sleep(3.5)


if __name__ == "__main__":
    main()