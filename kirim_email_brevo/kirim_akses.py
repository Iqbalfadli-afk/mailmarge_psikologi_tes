import time
import urllib.parse
import pandas as pd
import sib_api_v3_sdk
from sib_api_v3_sdk.rest import ApiException

# ==========================================
# KONFIGURASI BREVO
# ==========================================
# Ganti dengan API Key Brevo Anda (biasanya diawali dengan 'xkeysib-...')
BREVO_API_KEY = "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"

SENDER_EMAIL = "info@puspsitni.net"
SENDER_NAME = "Pusat Psikologi TNI"

# Ganti nama file ini sesuai batch yang ingin dikirim (misal: peserta_batch 4.4.xlsx)
FILE_EXCEL = "data_peserta_akses perubahan email.xlsx"

# Konfigurasi WhatsApp Panitia
NO_WA = "6287864843957"  # Nomor WhatsApp panitia (format 62)
PESAN_WA = "Saya sudah menerima link dan kode akses"
LINK_WA = f"https://wa.me/{NO_WA}?text={urllib.parse.quote(PESAN_WA)}"

# Konfigurasi Klien Brevo
configuration = sib_api_v3_sdk.Configuration()
configuration.api_key["api-key"] = BREVO_API_KEY
api_instance = sib_api_v3_sdk.TransactionalEmailsApi(
    sib_api_v3_sdk.ApiClient(configuration)
)


def buat_html_pesan(nama, sesi, link_test, kode_akses):
    return f"""
    <html>
    <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
        <p>Kepada Yth Peserta Psikotes <em>Online-Realtime</em> Puspsi TNI.</p>
        
        <p>Kami ucapkan terimakasih dan apresiasi yang tinggi kepada anda atas kesediaannya untuk ikut bergabung dalam kegiatan <strong>Cetak rekor MURI psikotes secara daring terbanyak dalam satu hari bersama Pusat Psikologi TNI (PUSPSI TNI)</strong>.</p>
        
        <p>Agar anda bisa melaksanakan psikotes tersebut sesuai dengan ketentuan, berikut ini hal-hal yang perlu anda perhatikan:</p>
        <ol>
            <li><em>Link</em> dan kode akses yang diberikan digunakan untuk masuk ke dalam sistem CAPT.</li>
            <li>Simpan, catat dan jangan diberikan kepada orang yang tidak berhak.</li>
            <li><em>Link</em> dan kode akses yang kami berikan bersifat individual dan rahasia.</li>
            <li>Dilarang menggunakan kode akses diluar dari sesi yang anda pilih karena akan berdampak pada kelancaran tes anda.</li>
        </ol>
        
        <p>Berikut kami kirimkan <strong>link dan kode akses</strong> yang nanti anda gunakan saat pelaksanaan tes.</p>
        <table style="border-collapse: collapse; margin-left: 20px;">
            <tr><td style="width: 120px;">Hari/tanggal</td><td>: Sabtu/19 September 2026</td></tr>
            <tr><td>Sesi</td><td>: <strong>{sesi}</strong></td></tr>
            <tr><td>Tempat</td><td>: Secara <em>online</em> di tempat masing-masing.</td></tr>
            <tr><td>Perangkat</td><td>: <em>Laptop/Tab/Smartphone</em> atau <em>Gadget</em> yang dapat terhubung dengan internet</td></tr>
            <tr><td>Link Test</td><td>: <a href="{link_test}" style="font-weight: bold; color: #0056b3;">{link_test}</a></td></tr>
            <tr><td>Kode Akses</td><td>: <span style="font-size: 18px; font-weight: bold; color: #d9534f;">{kode_akses}</span></td></tr>
        </table>
        
        <br>
        <div style="background-color: #f8f9fa; border-left: 4px solid #25D366; padding: 12px; margin: 15px 0;">
            <p style="margin: 0; font-weight: bold; color: #128C7E;">Catatan Penting:</p>
            <p style="margin: 5px 0 10px 0;">Apabila sudah menerima email ini dan sebagai bagian dari mekanisme daftar ulang, silakan konfirmasi dengan mengklik tombol WhatsApp di bawah ini untuk mengirimkan pesan konfirmasi:</p>
            
            <p style="text-align: center; margin: 15px 0;">
                <a href="{LINK_WA}" target="_blank" style="background-color: #25D366; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; font-weight: bold; display: inline-block;">
                    💬 Konfirmasi via WhatsApp
                </a>
            </p>
            
            <p style="margin: 0; font-size: 13px; color: #666;">Atau klik tautan berikut: <a href="{LINK_WA}" style="color: #075e54;">{LINK_WA}</a></p>
            <p style="text-align: center; font-size: 15px; font-weight: bold; margin-top: 10px; color: #333;">Pesan Otomatis: “Saya sudah menerima link dan kode akses”</p>
        </div>
        
        <p>Demikian kami sampaikan terimakasih atas perhatiannya.</p>
        <p>Hormat kami,</p>
        <br>
        <p><strong>Panitia</strong></p>
    </body>
    </html>
    """


def main():
    df = pd.read_excel(FILE_EXCEL)
    print(f"Mulai mengirim informasi akses ke {len(df)} peserta via Brevo...\n")

    for index, row in df.iterrows():
        email = str(row["EMAIL"]).strip()
        nama = str(row["NAMA"]).strip()
        sesi = str(row["SESI"]).strip()
        link_test = str(row["LINK_TEST"]).strip()
        kode_akses = str(row["KODE_AKSES"]).strip()

        pesan_html = buat_html_pesan(nama, sesi, link_test, kode_akses)

        # Konfigurasi payload email untuk Brevo
        send_smtp_email = sib_api_v3_sdk.SendSmtpEmail(
            to=[{"email": email, "name": nama}],
            sender={"name": SENDER_NAME, "email": SENDER_EMAIL},
            subject=f"Informasi Akses Psikotes Online Puspsi TNI - {nama}",
            html_content=pesan_html,
        )

        try:
            api_instance.send_transac_email(send_smtp_email)
            print(f"[{index+1}/{len(df)}] SUCCESS -> {email} ({sesi})")
        except ApiException as e:
            print(f"[{index+1}/{len(df)}] ERROR -> {email}: {e}")

        # Jeda waktu pengiriman untuk menghindari blokir rate limit
        time.sleep(3.5)


if __name__ == "__main__":
    main()