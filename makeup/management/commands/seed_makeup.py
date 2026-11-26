from decimal import Decimal
from django.core.management.base import BaseCommand
from makeup.models import MakeupProduct

MAKEUP_PRODUCTS = [
    ("Velvet Cloud Lip Tint", "Veloura Beauty", "lips", "Rosewood Kiss", "matte", "Airy soft-focus lip tint with blurred matte payoff.", Decimal("349.00"), 45),
    ("Glass Shine Lip Oil", "Lumina Cosmetics", "lips", "Peach Nectar", "glossy", "Non-sticky hydrating lip oil infused with jojoba and vitamin E.", Decimal("399.00"), 38),
    ("Satin Rouge Bullet Lipstick", "Maison Rouge", "lips", "Crimson Classic", "satin", "Creamy one-swipe pigment with comfortable satin wear.", Decimal("549.00"), 25),
    ("Precision Waterproof Lip Liner", "Veloura Beauty", "lips", "Spiced Chai", "matte", "Smudge-proof lip pencil for shaping and overlining.", Decimal("249.00"), 50),
    ("Plumping Peptide Lip Gloss", "GlowLab", "lips", "Crystal Berry", "glossy", "Cooling peptide gloss for fuller, mirror-shine lips.", Decimal("429.00"), 30),
    ("Second-Skin Serum Foundation", "Aura Skin", "face", "210 Warm Sand", "dewy", "Buildable medium-coverage foundation with hyaluronic acid.", Decimal("899.00"), 22),
    ("Soft-Matte Longwear Foundation", "Aura Skin", "face", "320 Golden Honey", "matte", "16-hour oil-control liquid foundation with natural blur.", Decimal("949.00"), 20),
    ("Brightening Liquid Concealer", "Lumina Cosmetics", "face", "150 Vanilla", "natural", "Crease-resistant under-eye and spot coverage concealer.", Decimal("449.00"), 40),
    ("Hydro-Grip Pore Blur Primer", "GlowLab", "face", "Translucent", "dewy", "Gripping gel primer that locks makeup in place all day.", Decimal("599.00"), 34),
    ("Silky Translucent Setting Powder", "Veloura Beauty", "face", "Soft Ivory", "matte", "Finely milled loose powder that sets without flashback.", Decimal("520.00"), 28),
    ("Micro-Mist Dewy Setting Spray", "GlowLab", "face", "Clear", "dewy", "Refreshing ultra-fine mist that melts powders into skin.", Decimal("480.00"), 35),
    ("Skin-Tint SPF 30 BB Cream", "Aura Skin", "face", "240 Medium Neutral", "natural", "Breathable everyday tint with sun protection.", Decimal("650.00"), 31),
    ("Sunset Rose 12-Pan Eyeshadow Palette", "Maison Rouge", "eyes", "Warm Terracotta", "shimmer", "Mix of buttery mattes and metallic shimmers.", Decimal("1150.00"), 18),
    ("Ultra-Fine Waterproof Liquid Eyeliner", "Veloura Beauty", "eyes", "Jet Black", "matte", "0.1mm brush tip for sharp, smudge-proof wings.", Decimal("329.00"), 55),
    ("Sky-High Tubing Volumizing Mascara", "Lumina Cosmetics", "eyes", "Obsidian Black", "natural", "Lengthens and curls lashes without flaking or smudging.", Decimal("499.00"), 42),
    ("Creamy Shimmer Eyeshadow Stick", "Maison Rouge", "eyes", "Champagne Pearl", "shimmer", "Twist-up waterproof shadow stick for quick eye looks.", Decimal("379.00"), 36),
    ("Gel Kohl Tightline Pencil", "Veloura Beauty", "eyes", "Espresso Brown", "matte", "Smooth waterproof pencil for waterline and smoky smudge.", Decimal("279.00"), 44),
    ("Micro-Blade Precision Brow Pencil", "Aura Skin", "brows", "Soft Ash Brown", "natural", "Ultra-slim tip for drawing realistic hair-like strokes.", Decimal("299.00"), 48),
    ("Strong-Hold Clear Brow Sculpt Gel", "GlowLab", "brows", "Clear", "natural", "Flake-free laminated brow gel with dual-sided spoolie.", Decimal("349.00"), 39),
    ("Tinted Fiber Volumizing Brow Mascara", "Aura Skin", "brows", "Dark Espresso", "natural", "Adds fullness and soft hold in one quick brush.", Decimal("320.00"), 33),
    ("Soft-Pinch Liquid Blush", "Veloura Beauty", "cheeks", "guava Pink", "dewy", "Highly pigmented weightless liquid blush that blends easily.", Decimal("459.00"), 41),
    ("Velvet Baked Powder Blush", "Maison Rouge", "cheeks", "Sunlit Coral", "satin", "Silky buildable blush with a soft-focus healthy flush.", Decimal("489.00"), 27),
    ("Cream Contour & Bronzer Stick", "Aura Skin", "cheeks", "Toasted Almond", "matte", "Cream-to-powder sculpt stick for effortless definition.", Decimal("539.00"), 29),
    ("Liquid Pearl Highlighter Drops", "Lumina Cosmetics", "cheeks", "Moonlit Gold", "shimmer", "Lit-from-within liquid luminizer for cheekbones and brow bone.", Decimal("499.00"), 26),
    ("Cloud-Soft Microfiber Makeup Sponge", "GlowLab", "tools", "Blush Pink", "natural", "Latex-free blending sponge for seamless liquid and cream application.", Decimal("229.00"), 60),
]


class Command(BaseCommand):
    help = "Seeds 25 makeup products into the database."

    def handle(self, *args, **kwargs):
        created_count = 0
        for name, brand, category, shade, finish, description, price, stock in MAKEUP_PRODUCTS:
            _, created = MakeupProduct.objects.get_or_create(
                name=name,
                shade=shade,
                defaults={
                    "brand": brand,
                    "category": category,
                    "finish": finish,
                    "description": description,
                    "price": price,
                    "stock": stock,
                    "is_available": stock > 0,
                },
            )
            if created:
                created_count += 1
        self.stdout.write(
            self.style.SUCCESS(f"Seeded {created_count} makeup products. Total rows: {MakeupProduct.objects.count()}")
        )