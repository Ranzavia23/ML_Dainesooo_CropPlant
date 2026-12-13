"""Katalog metadata tanaman, parameter input, dan aset ilustrasi lokal."""

from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATASET_PATH = BASE_DIR / "dataset" / "Crop_recommendation.csv"
ARTIFACTS_DIR = BASE_DIR / "model" / "artifacts"


@dataclass(frozen=True)
class CropInfo:
    """Metadata tampilan untuk setiap jenis tanaman pada dataset."""

    key: str
    nama_id: str
    emoji: str
    bg_color: str
    kategori: str
    ringkasan: str


CROP_CATALOG: dict[str, CropInfo] = {
    "rice": CropInfo("rice", "Padi", "🌾", "#FEF9C3", "Pangan", "Tumbuh optimal di lahan lembap dengan curah hujan tinggi."),
    "maize": CropInfo("maize", "Jagung", "🌽", "#FEF08A", "Pangan", "Membutuhkan sinar matahari penuh dan drainase baik."),
    "chickpea": CropInfo("chickpea", "Kacang Arab", "🫘", "#FDE68A", "Kacang-kacangan", "Cocok pada tanah dengan pH netral hingga sedikit basa."),
    "kidneybeans": CropInfo("kidneybeans", "Kacang Merah", "🫛", "#FECACA", "Kacang-kacangan", "Memerlukan kelembapan cukup dan suhu sejuk-sedang."),
    "pigeonpeas": CropInfo("pigeonpeas", "Kacang Gude", "🌱", "#DCFCE7", "Kacang-kacangan", "Tahan kondisi kering dengan kebutuhan fosfor sedang."),
    "mothbeans": CropInfo("mothbeans", "Kacang Ngengat", "🌿", "#E0F2FE", "Kacang-kacangan", "Adaptif pada daerah bersuhu hangat dan curah hujan rendah."),
    "mungbean": CropInfo("mungbean", "Kacang Hijau", "🫛", "#D1FAE5", "Kacang-kacangan", "Tumbuh cepat di iklim tropis dengan suhu hangat."),
    "blackgram": CropInfo("blackgram", "Kacang Hitam", "🫘", "#E2E8F0", "Kacang-kacangan", "Menyukai kelembapan sedang dan unsur hara seimbang."),
    "lentil": CropInfo("lentil", "Lentil", "🥣", "#FFEDD5", "Kacang-kacangan", "Optimal di iklim sejuk dengan curah hujan rendah-sedang."),
    "pomegranate": CropInfo("pomegranate", "Delima", "🍎", "#FFE4E6", "Buah", "Menyukai tanah gembur dengan curah hujan sedang."),
    "banana": CropInfo("banana", "Pisang", "🍌", "#FEF9C3", "Buah", "Membutuhkan kalium tinggi, suhu hangat, dan kelembapan tinggi."),
    "mango": CropInfo("mango", "Mangga", "🥭", "#FFEDD5", "Buah", "Tumbuh baik di iklim tropis hangat dengan pH sedikit asam."),
    "grapes": CropInfo("grapes", "Anggur", "🍇", "#F3E8FF", "Buah", "Memerlukan kandungan kalium dan fosfor tinggi."),
    "watermelon": CropInfo("watermelon", "Semangka", "🍉", "#DCFCE7", "Buah", "Cocok di suhu hangat dengan kebutuhan nitrogen tinggi."),
    "muskmelon": CropInfo("muskmelon", "Melon", "🍈", "#ECFCCB", "Buah", "Optimal pada tanah berpasir dengan kelembapan tinggi."),
    "apple": CropInfo("apple", "Apel", "🍏", "#DCFCE7", "Buah", "Tumbuh optimal di dataran tinggi bersuhu sejuk."),
    "orange": CropInfo("orange", "Jeruk", "🍊", "#FFEDD5", "Buah", "Membutuhkan kelembapan tinggi dan tanah agak asam-netral."),
    "papaya": CropInfo("papaya", "Pepaya", "🥭", "#FEF3C7", "Buah", "Menyukai suhu tropis hangat dan kelembapan udara tinggi."),
    "coconut": CropInfo("coconut", "Kelapa", "🥥", "#E0F2FE", "Perkebunan", "Cocok di daerah pesisir lembap dengan curah hujan tinggi."),
    "cotton": CropInfo("cotton", "Kapas", "☁️", "#F1F5F9", "Perkebunan", "Memerlukan nitrogen tinggi dan suhu hangat."),
    "jute": CropInfo("jute", "Rami / Yute", "🌾", "#E2E8F0", "Perkebunan", "Tumbuh subur pada kelembapan dan curah hujan tinggi."),
    "coffee": CropInfo("coffee", "Kopi", "☕", "#EDE9FE", "Perkebunan", "Optimal di daerah sejuk-hangat dengan curah hujan tinggi."),
}

FEATURED_CROP_KEYS = [
    "rice",
    "maize",
    "banana",
    "papaya",
    "coconut",
    "mango",
    "watermelon",
    "muskmelon",
    "orange",
    "coffee",
]

AGRICULTURE_TIPS = [
    "Pemupukan seimbang N-P-K membantu menjaga kesuburan tanah dan meningkatkan produktivitas panen.",
    "Uji pH tanah secara berkala sebelum masa tanam agar penyerapan unsur hara oleh akar tetap maksimal.",
    "Sesuaikan jadwal tanam dengan pola curah hujan dan kelembapan lokal untuk menekan risiko gagal panen.",
    "Rotasi tanaman antara kelompok serealia dan kacang-kacangan membantu menjaga kadar nitrogen alami tanah.",
]

PARAMETER_SPEC = {
    "N": {"label": "Nitrogen (N) (mg/kg)", "min": 0.0, "max": 150.0, "default": 90.0, "step": 1.0},
    "P": {"label": "Fosfor (P) (mg/kg)", "min": 0.0, "max": 150.0, "default": 42.0, "step": 1.0},
    "K": {"label": "Kalium (K) (mg/kg)", "min": 0.0, "max": 210.0, "default": 43.0, "step": 1.0},
    "ph": {"label": "pH Tanah", "min": 3.5, "max": 10.0, "default": 6.5, "step": 0.05},
    "temperature": {"label": "Suhu (°C)", "min": 8.0, "max": 45.0, "default": 25.0, "step": 0.5},
    "humidity": {"label": "Kelembapan Udara (%)", "min": 10.0, "max": 100.0, "default": 80.0, "step": 0.5},
    "rainfall": {"label": "Curah Hujan (mm/tahun)", "min": 20.0, "max": 320.0, "default": 200.0, "step": 1.0},
}

SAMPLE_PRESETS: dict[str, dict[str, float]] = {
    "Lahan Sawah": {"N": 80.0, "P": 48.0, "K": 40.0, "ph": 6.4, "temperature": 23.5, "humidity": 82.5, "rainfall": 236.0},
    "Dataran Tinggi": {"N": 21.0, "P": 134.0, "K": 200.0, "ph": 5.9, "temperature": 22.5, "humidity": 92.5, "rainfall": 113.0},
    "Tropis Hangat": {"N": 20.0, "P": 27.0, "K": 30.0, "ph": 5.8, "temperature": 31.0, "humidity": 50.0, "rainfall": 95.0},
    "Perkebunan": {"N": 101.0, "P": 29.0, "K": 30.0, "ph": 6.8, "temperature": 25.5, "humidity": 59.0, "rainfall": 158.0},
}


def get_crop_info(label_key: str) -> CropInfo:
    """Mengambil metadata tanaman berdasarkan key label dataset."""
    normalized = label_key.strip().lower()
    if normalized in CROP_CATALOG:
        return CROP_CATALOG[normalized]
    return CropInfo(
        key=normalized,
        nama_id=label_key.title(),
        emoji="🌱",
        bg_color="#DCFCE7",
        kategori="Lainnya",
        ringkasan="Rekomendasi tanaman berdasarkan profil tanah dan iklim.",
    )


def get_hero_svg() -> str:
    """Mengembalikan ilustrasi vektor SVG lokal (single-line agar aman di Markdown HTML)."""
    return (
        '<svg viewBox="0 0 260 186" width="100%" height="162" xmlns="http://www.w3.org/2000/svg" '
        'role="img" aria-label="Ilustrasi Pertanian Cerdas">'
        '<rect x="6" y="6" width="248" height="174" rx="20" fill="#FFFFFF" fill-opacity="0.82" stroke="#C8E6C9" stroke-width="1.5"/>'
        '<circle cx="204" cy="46" r="19" fill="#FDE047" opacity="0.88"/>'
        '<path d="M22 146 Q90 118 156 140 T238 136 L238 166 L22 166 Z" fill="#81C784"/>'
        '<path d="M22 155 Q116 135 238 151 L238 168 L22 168 Z" fill="#388E3C"/>'
        '<g transform="translate(88, 52)">'
        '<path d="M40 90 L40 30" stroke="#1B5E20" stroke-width="5" stroke-linecap="round"/>'
        '<path d="M40 56 C20 51, 14 35, 28 24 C38 30, 42 42, 40 56 Z" fill="#66BB6A"/>'
        '<path d="M40 45 C60 40, 68 23, 54 12 C42 18, 39 32, 40 45 Z" fill="#2E7D32"/>'
        '<circle cx="40" cy="22" r="6.5" fill="#A5D6A7"/>'
        '</g>'
        '<rect x="28" y="30" width="70" height="32" rx="8" fill="#F1F8E9" stroke="#A5D6A7"/>'
        '<text x="63" y="45" text-anchor="middle" font-size="9" font-weight="700" fill="#1B5E20" font-family="sans-serif">N · P · K</text>'
        '<text x="63" y="56" text-anchor="middle" font-size="8" fill="#33691E" font-family="sans-serif">pH · Iklim</text>'
        '<rect x="156" y="90" width="72" height="28" rx="8" fill="#FFFFFF" stroke="#A5D6A7"/>'
        '<text x="192" y="107" text-anchor="middle" font-size="9" font-weight="700" fill="#2E7D32" font-family="sans-serif">Naive Bayes</text>'
        '</svg>'
    )
