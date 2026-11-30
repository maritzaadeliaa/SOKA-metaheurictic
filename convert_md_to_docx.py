import os
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def create_script_docx():
    doc = Document()
    
    # Page setup (A4, normal margin)
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)

    # Styles
    styles = doc.styles
    normal_style = styles['Normal']
    normal_style.font.name = 'Calibri'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(4)
    run_title = p_title.add_run("PANDUAN & SCRIPT VIDEO DEMO SIMULASI SOKA")
    run_title.font.name = 'Calibri'
    run_title.font.size = Pt(18)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D) # Navy

    # Subtitle
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(16)
    run_sub = p_sub.add_run("Fokus: Spesifikasi Cluster & Bedah Lengkap 6 Grafik Hasil Simulasi")
    run_sub.font.size = Pt(12)
    run_sub.font.italic = True
    run_sub.font.color.rgb = RGBColor(0x4A, 0x55, 0x68)

    # Intro note
    p_desc = doc.add_paragraph()
    p_desc.paragraph_format.space_after = Pt(14)
    r_desc = p_desc.add_run(
        "Dokumen naskah video demo untuk Kelompok 3 (SOKA). Alur video langsung berfokus ke inti: "
        "Setup Datacenter/VM → Bedah Tuntas 6 Grafik Hasil & Alasannya → Kesimpulan Rekomendasi."
    )
    r_desc.font.size = Pt(10.5)

    # Heading 1: Pembagian Peran
    h1 = doc.add_paragraph()
    h1.paragraph_format.space_before = Pt(12)
    h1.paragraph_format.space_after = Pt(8)
    r_h1 = h1.add_run("1. Ringkasan Pembagian Peran (Orang 1 – 5)")
    r_h1.font.size = Pt(14)
    r_h1.font.bold = True
    r_h1.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)

    # Table: Pembagian Peran
    table_data = [
        ("Peran", "Bagian yang Dibahas", "Objek Visual yang Ditampilkan"),
        ("Orang 1", "Setup Lingkungan: Datacenter, VM Heterogen, & Dataset", "Slide Setup / Tabel README"),
        ("Orang 2", "Grafik 1 & 2: Makespan & Throughput (+ Alasannya)", "komparasi_makespan.png & komparasi_throughput.png"),
        ("Orang 3", "Grafik 3 & 4: Total Cost & Resource Utilization (+ Alasannya)", "komparasi_total_cost.png & komparasi_utilization.png"),
        ("Orang 4", "Grafik 5 & 6: Degree of Imbalance & Scheduling Time (+ Alasannya)", "komparasi_imbalance.png & komparasi_scheduling_time.png"),
        ("Orang 5", "Ringkasan Komparasi: Matriks Keunggulan & Rekomendasi Akhir", "Slide Tabel Komparasi & Rekomendasi"),
    ]

    table = doc.add_table(rows=len(table_data), cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    col_widths = [Inches(1.1), Inches(2.8), Inches(2.4)]

    for row_idx, row in enumerate(table.rows):
        is_header = (row_idx == 0)
        # cantSplit and tblHeader
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        if is_header:
            trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

        for col_idx, cell in enumerate(row.cells):
            cell.width = col_widths[col_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
            
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            
            text_val = table_data[row_idx][col_idx]
            run = p.add_run(text_val)
            run.font.name = 'Calibri'
            
            if is_header:
                set_cell_background(cell, "1B365D")
                run.font.bold = True
                run.font.size = Pt(10)
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                bg_color = "F7FAFC" if row_idx % 2 == 1 else "FFFFFF"
                set_cell_background(cell, bg_color)
                run.font.size = Pt(9.5)
                if col_idx == 0:
                    run.font.bold = True
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                else:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # Spacing
    p_space = doc.add_paragraph()
    p_space.paragraph_format.space_before = Pt(14)
    p_space.paragraph_format.space_after = Pt(4)

    # Heading 2: Naskah Lengkap
    h2 = doc.add_paragraph()
    h2.paragraph_format.space_before = Pt(12)
    h2.paragraph_format.space_after = Pt(8)
    r_h2 = h2.add_run("2. Naskah Script Lengkap per Orang")
    r_h2.font.size = Pt(14)
    r_h2.font.bold = True
    r_h2.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)

    scripts = [
        {
            "role": "Orang 1",
            "topic": "Pembuka Cepat & Setup Infrastruktur CloudSim",
            "visual": "Slide judul singkat lalu langsung tampilkan tabel Host, VM, dan Dataset di README/Slide.",
            "text": (
                "\"Halo semuanya, kami dari Kelompok 3 akan mendemonstrasikan hasil simulasi Task Scheduling "
                "pada CloudSim 3.0.3 yang membandingkan dua metaheuristik: Tabu Search dan Flower Pollination Algorithm (FPA).\n\n"
                "Sebelum masuk ke grafik hasil, lingkungan simulasi yang kami bangun terdiri dari:\n"
                "• 2 Datacenter dengan 10 Host fisik (4 Host High Performance 3.000 MIPS dan 6 Host Standard 1.500 MIPS).\n"
                "• 16 VM heterogen yang dibagi dalam 3 tier: 4 VM Compute (2.500 MIPS, tarif sewa 150 G$/s), "
                "6 VM Standard (1.500 MIPS, 40 G$/s), dan 6 VM Light (800 MIPS, 18 G$/s).\n"
                "• Seluruh skenario diuji pada dataset riil Google Cloud Jobs (GoCJ 100 sampai 1.000 task) "
                "dan dataset Sintetik hingga 10.000 task.\n\n"
                "Selanjutnya, rekan-rekan saya akan membedah keenam grafik hasil simulasi beserta alasan di balik kinerjanya.\""
            )
        },
        {
            "role": "Orang 2",
            "topic": "Bedah Grafik 1 (Makespan) & Grafik 2 (Throughput)",
            "visual": "Tampilkan bergantian results/grafik/komparasi_makespan.png dan results/grafik/komparasi_throughput.png.",
            "text": (
                "\"Saya akan membahas metrik waktu eksekusi:\n\n"
                "1. Grafik Makespan (Waktu Selesai): Terlihat kurva Tabu Search konsisten berada di bawah FPA, "
                "yang berarti Tabu Search menyelesaikan seluruh task dengan waktu lebih singkat.\n"
                "Alasannya: Tabu Search memiliki operator khusus bernama Critical VM Move. Setiap kali terjadi penumpukan "
                "beban di satu VM paling lambat (bottleneck), algoritma langsung memindahkan task dari VM tersebut ke VM lain "
                "yang longgar, sehingga batas makespan langsung terpangkas.\n\n"
                "2. Grafik Throughput (Task per Detik): Berbanding lurus dengan makespan, throughput Tabu Search lebih tinggi dibandingkan FPA.\n"
                "Alasannya: Karena rumus Throughput adalah jumlah task dibagi waktu selesai (Makespan), maka efisiensi waktu "
                "Tabu Search otomatis membuat sistem mampu menyelesaikan volume task per detiknya secara lebih produktif.\""
            )
        },
        {
            "role": "Orang 3",
            "topic": "Bedah Grafik 3 (Total Cost) & Grafik 4 (Resource Utilization)",
            "visual": "Tampilkan bergantian results/grafik/komparasi_total_cost.png dan results/grafik/komparasi_utilization.png.",
            "text": (
                "\"Berikutnya, mari kita lihat metrik biaya dan efisiensi sumber daya:\n\n"
                "3. Grafik Total Cost (Biaya Sewa VM): Pada grafik ini, Flower Pollination Algorithm (FPA) mampu bersaing sangat ketat "
                "dan sering kali menghasilkan total biaya sewa yang lebih hemat dibanding Tabu Search.\n"
                "Alasannya: FPA menggunakan mekanisme penyerbukan lokal (crossover 80%), yang secara acak dan fleksibel menukar penugasan task antarbunga. "
                "Hal ini mempermudah task dialihkan dari VM Compute yang bertarif mahal (150 G$/s) ke VM Standard atau Light yang jauh lebih murah (18–40 G$/s).\n\n"
                "4. Grafik Resource Utilization (Pemanfaatan CPU): Kedua algoritma sama-sama luar biasa dengan utilisasi di atas 97% hingga 99%.\n"
                "Alasannya: Baik memori Tabu List pada TS maupun eksplorasi kawanan pada FPA berhasil mencegah terjadinya VM menganggur (idle). "
                "Beban kerja didistribusikan ke seluruh 16 VM secara aktif sepanjang siklus eksekusi.\""
            )
        },
        {
            "role": "Orang 4",
            "topic": "Bedah Grafik 5 (Degree of Imbalance) & Grafik 6 (Scheduling Time)",
            "visual": "Tampilkan bergantian results/grafik/komparasi_imbalance.png dan results/grafik/komparasi_scheduling_time.png.",
            "text": (
                "\"Saya akan menjelaskan dua grafik krusial berikutnya:\n\n"
                "5. Grafik Degree of Imbalance (Ketimpangan Beban Antar-VM): Nilai Degree of Imbalance Tabu Search sangat stabil dan mendekati angka 0 (nol), "
                "sedangkan FPA memiliki sedikit fluktuasi.\n"
                "Alasannya: Tabu Search selalu mengecek VM dengan beban kerja tertinggi dan terendah secara presisi di setiap iterasi, "
                "sehingga perbedaan waktu kerja antar-16 VM menjadi sangat seragam.\n\n"
                "6. Grafik Scheduling Time (Waktu Komputasi Algoritma): Pada grafik ini, FPA jauh lebih cepat dan konstan waktu komputasinya "
                "dibandingkan Tabu Search, terutama saat jumlah task melonjak hingga ribuan.\n"
                "Alasannya: Tabu Search harus mengevaluasi seluruh ruang kandidat tetangga (neighborhood) dan mengecek status Tabu List di setiap langkah, "
                "sementara FPA menghitung generasi solusi berbasis rumus vektor matematis (Lévy flight) yang sangat ringan dan cepat dieksekusi.\""
            )
        },
        {
            "role": "Orang 5",
            "topic": "Matriks Komparasi Akhir, Rekomendasi, & Penutup",
            "visual": "Tampilkan tabel ringkasan perbandingan atau Slide Kesimpulan akhir.",
            "text": (
                "\"Dari keenam grafik yang telah dibedah, kami dapat menarik kesimpulan dan rekomendasi penggunaan di industri komputasi awan:\n\n"
                "1. Pilih Tabu Search jika: Sistem Anda memiliki Service Level Agreement (SLA) berbasis waktu yang sangat ketat "
                "(membutuhkan Makespan minimum) dan mengutamakan keseimbangan beban kerja yang merata di cluster.\n\n"
                "2. Pilih Flower Pollination Algorithm jika: Sistem Anda menghadapi variasi workload dinamis skala besar dan prioritas utamanya "
                "adalah penghematan biaya sewa (Total Cost) dengan waktu penjadwalan yang instan.\n\n"
                "Sekian demonstrasi dan bedah hasil simulasi dari Kelompok 3. Terima kasih.\""
            )
        }
    ]

    for item in scripts:
        # Header block for each person
        p_role = doc.add_paragraph()
        p_role.paragraph_format.space_before = Pt(14)
        p_role.paragraph_format.space_after = Pt(2)
        r_role = p_role.add_run(f"👤 {item['role']} — {item['topic']}")
        r_role.font.bold = True
        r_role.font.size = Pt(12)
        r_role.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)

        # Visual note
        p_vis = doc.add_paragraph()
        p_vis.paragraph_format.space_before = Pt(0)
        p_vis.paragraph_format.space_after = Pt(6)
        r_vis_lbl = p_vis.add_run("Tampilan Visual: ")
        r_vis_lbl.font.bold = True
        r_vis_lbl.font.size = Pt(10)
        r_vis_lbl.font.color.rgb = RGBColor(0x71, 0x80, 0x96)
        
        r_vis_val = p_vis.add_run(item['visual'])
        r_vis_val.font.italic = True
        r_vis_val.font.size = Pt(10)
        r_vis_val.font.color.rgb = RGBColor(0x71, 0x80, 0x96)

        # Speech box (single cell table with nice border)
        box_table = doc.add_table(rows=1, cols=1)
        box_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        box_table.autofit = False
        box_cell = box_table.cell(0, 0)
        box_cell.width = Inches(6.27)
        set_cell_background(box_cell, "F8FAFC")
        set_cell_margins(box_cell, top=140, bottom=140, left=180, right=180)
        
        # Left border only (accent line)
        tcPr = box_cell._tc.get_or_add_tcPr()
        borders = parse_xml(f'''
            <w:tcBorders {nsdecls("w")}>
                <w:top w:val="none"/>
                <w:left w:val="single" w:sz="24" w:space="0" w:color="3182CE"/>
                <w:bottom w:val="none"/>
                <w:right w:val="none"/>
            </w:tcBorders>
        ''')
        tcPr.append(borders)

        p_speech = box_cell.paragraphs[0]
        p_speech.paragraph_format.space_before = Pt(2)
        p_speech.paragraph_format.space_after = Pt(2)
        p_speech.paragraph_format.line_spacing = 1.15
        
        paragraphs_text = item['text'].split('\n\n')
        for i_p, p_text in enumerate(paragraphs_text):
            if i_p > 0:
                p_curr = box_cell.add_paragraph()
                p_curr.paragraph_format.space_before = Pt(4)
                p_curr.paragraph_format.space_after = Pt(2)
                p_curr.paragraph_format.line_spacing = 1.15
            else:
                p_curr = p_speech
            
            r_sp = p_curr.add_run(p_text)
            r_sp.font.name = 'Calibri'
            r_sp.font.size = Pt(10.5)
            r_sp.font.color.rgb = RGBColor(0x2D, 0x37, 0x48)

    # Heading 3: Panduan Visual Saat Rekaman
    h3 = doc.add_paragraph()
    h3.paragraph_format.space_before = Pt(18)
    h3.paragraph_format.space_after = Pt(8)
    r_h3 = h3.add_run("3. Panduan Teknis & Urutan Visual Saat Rekaman")
    r_h3.font.size = Pt(14)
    r_h3.font.bold = True
    r_h3.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)

    guide_steps = [
        "Orang 1: Buka file README.md bagian tabel Host dan VM (atau Slide 3 web presentasi).",
        "Orang 2: Buka gambar results/grafik/komparasi_makespan.png lalu beralih ke komparasi_throughput.png.",
        "Orang 3: Buka gambar results/grafik/komparasi_total_cost.png lalu beralih ke komparasi_utilization.png.",
        "Orang 4: Buka gambar results/grafik/komparasi_imbalance.png lalu beralih ke komparasi_scheduling_time.png.",
        "Orang 5: Buka slide kesimpulan akhir di web presentation (docs/index.html slide 9) atau tabel perbandingan."
    ]

    for step in guide_steps:
        p_s = doc.add_paragraph(style='List Bullet')
        p_s.paragraph_format.space_before = Pt(2)
        p_s.paragraph_format.space_after = Pt(2)
        r_s = p_s.add_run(step)
        r_s.font.size = Pt(10.5)

    output_path = "SCRIPT_DEMO_VIDEO.docx"
    doc.save(output_path)
    print(f"File Word berhasil dibuat: {output_path}")

if __name__ == '__main__':
    create_script_docx()

