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
    """Mengembalikan ilustrasi vektor botani lokal (single-line agar aman di Markdown HTML)."""
    return (
        '<svg viewBox="0 0 280 200" width="100%" height="178" xmlns="http://www.w3.org/2000/svg" '
        'role="img" aria-label="Ilustrasi Botani Pertanian Presisi">'
        '<rect x="6" y="6" width="268" height="188" rx="18" fill="#FAF8F3" stroke="#DDD6C7" stroke-width="1.4"/>'
        '<circle cx="216" cy="52" r="24" fill="#E8C7A1" opacity="0.55"/>'
        '<circle cx="216" cy="52" r="14" fill="#C86428" opacity="0.82"/>'
        '<path d="M18 152 Q92 126 164 146 T262 140 L262 178 Q262 184 256 184 L24 184 Q18 184 18 178 Z" fill="#2D6A4F" opacity="0.22"/>'
        '<path d="M18 162 Q122 140 262 158 L262 178 Q262 184 256 184 L24 184 Q18 184 18 178 Z" fill="#1B4332" opacity="0.88"/>'
        '<g transform="translate(96, 46)">'
        '<path d="M44 106 C44 74, 44 50, 44 26" stroke="#1B4332" stroke-width="3.6" stroke-linecap="round"/>'
        '<path d="M44 72 C20 66, 12 46, 29 34 C41 42, 45 56, 44 72 Z" fill="#40916C"/>'
        '<path d="M44 56 C68 50, 77 30, 59 18 C46 26, 43 42, 44 56 Z" fill="#1B4332"/>'
        '<path d="M44 38 C32 30, 31 16, 44 9 C56 16, 56 30, 44 38 Z" fill="#52B788"/>'
        '</g>'
        '<rect x="24" y="28" width="84" height="38" rx="10" fill="#FFFFFF" stroke="#DDD6C7" stroke-width="1.2"/>'
        '<text x="66" y="45" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1B4332" font-family="monospace">N · P · K</text>'
        '<text x="66" y="57" text-anchor="middle" font-size="8.2" fill="#5A675F" font-family="sans-serif">pH · Suhu · Hujan</text>'
        '<rect x="172" y="106" width="82" height="28" rx="9" fill="#FFFFFF" stroke="#DDD6C7" stroke-width="1.2"/>'
        '<text x="213" y="123" text-anchor="middle" font-size="8.8" font-weight="700" fill="#C86428" font-family="monospace">GAUSSIAN NB</text>'
        '</svg>'
    )
