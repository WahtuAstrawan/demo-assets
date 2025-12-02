import asyncio                 # Modul untuk menjalankan fungsi asynchronous
import edge_tts               # Library utama untuk Text-to-Speech Microsoft Edge

text = """
Jangan lupa subscribe ke channel kode awan ya!
"""                           # Teks yang akan diubah menjadi suara

voice = "id-ID-ArdiNeural"     # Jenis voice
rate = "+15%"                  # Kecepatan bicara (+ lebih cepat, - lebih lambat)
pitch = "+10Hz"                # Tinggi suara (+ lebih tinggi, - lebih rendah)
volume = "+5%"                 # Besar volume suara (+ lebih keras, - lebih lembut)

output_audio = "output.mp3"    # Nama file audio hasil TTS
output_srt = "output.srt"      # Nama file Subtitle SRT

async def main():

    # Membuat objek TTS dengan konfigurasi sesuai parameter di atas
    communicate = edge_tts.Communicate(
        text=text,             # Teks yang akan dibacakan
        voice=voice,           # Jenis suara yang digunakan
        rate=rate,             # Kecepatan bicara
        volume=volume,         # Volume suara
        pitch=pitch            # Pitch suara
    )

    submaker = edge_tts.SubMaker()   # Objek untuk memproses subtitle (SRT)

    # Membuka file output audio sebagai file biner (wb = write binary)
    with open(output_audio, "wb") as file:

        # Melakukan streaming data TTS secara bertahap
        async for chunk in communicate.stream():

            # Jika chunk berisi data audio, tulis ke file mp3
            if chunk["type"] == "audio":
                file.write(chunk["data"])

            # Jika chunk berisi informasi timing kata atau kalimat
            # digunakan untuk membangun subtitle SRT
            elif chunk["type"] in ("WordBoundary", "SentenceBoundary"):
                submaker.feed(chunk)

    # Setelah audio selesai diproses, buat file subtitle SRT
    with open(output_srt, "w", encoding="utf-8") as file:
        file.write(submaker.get_srt())   # Menulis hasil SRT ke file


asyncio.run(main())            # Menjalankan fungsi asynchronous main()
