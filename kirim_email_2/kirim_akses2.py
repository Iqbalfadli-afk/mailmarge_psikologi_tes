import time
import urllib.parse
import pandas as pd
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

# ==========================================
# KONFIGURASI
# ==========================================
SENDGRID_API_KEY = (
    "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"
)
SENDER_EMAIL = "panitia@puspsitni.net"
SENDER_NAME = "Pusat Psikologi TNI"

# Ganti nama file ini sesuai batch yang ingin dikirim (misal: peserta_batch1.xlsx)
FILE_EXCEL = "data_peserta_akses.xlsx"

# Konfigurasi WhatsApp Panitia
NO_WA = "6287864843957"  # Ganti dengan nomor WhatsApp panitia (gunakan format 62)
PESAN_WA = "Saya sudah menerima link dan kode akses"
LINK_WA = f"https://wa.me/{NO_WA}?text={urllib.parse.quote(PESAN_WA)}"

sg_client = SendGridAPIClient(SENDGRID_API_KEY)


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
  print(f"Mulai mengirim informasi akses ke {len(df)} peserta...\n")

  for index, row in df.iterrows():
    email = str(row["EMAIL"]).strip()
    nama = str(row["NAMA"]).strip()
    sesi = str(row["SESI"]).strip()  # Mengambil data dari kolom SESI di Excel
    link_test = str(row["LINK_TEST"]).strip()
    kode_akses = str(row["KODE_AKSES"]).strip()

    pesan_html = buat_html_pesan(nama, sesi, link_test, kode_akses)

    message = Mail(
        from_email=(SENDER_EMAIL, SENDER_NAME),
        to_emails=(email, nama),
        subject=f"Informasi Akses Psikotes Online Puspsi TNI - {nama}",
        html_content=pesan_html,
    )

    try:
      res = sg_client.send(message)
      if res.status_code == 202:
        print(f"[{index+1}/{len(df)}] SUCCESS -> {email} ({sesi})")
      else:
        print(f"[{index+1}/{len(df)}] FAILED -> {email}")
    except Exception as e:
      print(f"[{index+1}/{len(df)}] ERROR -> {email}: {e}")

    time.sleep(3.5)


if __name__ == "__main__":
  main()