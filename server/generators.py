"""Deterministic question generators and a fixed item bank.

Math answers are computed, never typed by hand. Arabic and science items come
from the fixed bank below; each item carries its own answer, so the answer sheet
is generated from the same data as the questions.
"""
import random

BANK = {
    "hamza": [
        ("أكمل: ...لم الطفلُ الدرسَ. (همزة قطع أم وصل)", "أَلِمَ — همزة قطع"),
        ("اكتب الكلمة الصحيحة: است...مل الطالبُ القلمَ.", "استعمل — همزة وصل"),
        ("حوّل: أخذ ← في جملة مفيدة", "أخذ محمدٌ كتابَه."),
        ("أي الكلمتين همزتها وصل: (ابن / أب)؟", "ابن"),
        ("أكمل: ...جتهدَ الطالبُ في مذاكرته.", "اجتهد — همزة وصل"),
    ],
    "plural": [
        ("اجمع: مُعلِّم", "مُعلِّمون"),
        ("اجمع: مُعلِّمة", "مُعلِّمات"),
        ("اجمع: كتاب", "كتب"),
        ("اجمع: تلميذ", "تلاميذ"),
        ("اجمع: مهندس", "مهندسون"),
    ],
    "sentence": [
        ("حدّد المبتدأ والخبر: الطالبُ مجتهدٌ.", "المبتدأ: الطالبُ — الخبر: مجتهدٌ"),
        ("حدّد المبتدأ والخبر: الحديقةُ واسعةٌ.", "المبتدأ: الحديقةُ — الخبر: واسعةٌ"),
        ("أكمل: القمرُ ...", "القمرُ منيرٌ"),
        ("حوّل الجملة إلى مبتدأ وخبر: يلعبُ الأولادُ", "الأولادُ لاعبون"),
    ],
    "object": [
        ("استخرج المفعول به: قرأَ أحمدُ الكتابَ.", "الكتابَ"),
        ("استخرج المفعول به: شربَ الطفلُ اللبنَ.", "اللبنَ"),
        ("أكمل: كتبَ التلميذُ ...", "كتبَ التلميذُ الواجبَ"),
    ],
    "spelling": [
        ("أكمل بالتاء المناسبة: مدرس...", "مدرسة (تاء مربوطة)"),
        ("أكمل بالتاء المناسبة: بيت...", "بيت (تاء مفتوحة)"),
        ("أكمل بالألف المناسبة: هد...", "هدى (ألف مقصورة)"),
    ],
    "opposites": [
        ("الضد: طويل", "قصير"),
        ("الضد: كبير", "صغير"),
        ("الضد: سعيد", "حزين"),
        ("الضد: نظيف", "متسخ"),
        ("الضد: قوي", "ضعيف"),
    ],
    "body": [
        ("ما وظيفة الجهاز الهضمي؟", "هضم الطعام وامتصاص العناصر الغذائية"),
        ("ما العضو الذي يضخ الدم في الجسم؟", "القلب"),
        ("ما وظيفة الرئتين؟", "تبادل الغازات: أخذ الأكسجين وطرد ثاني أكسيد الكربون"),
    ],
    "matter": [
        ("اذكر حالات المادة الثلاث.", "صلبة، سائلة، غازية"),
        ("ماذا يحدث للماء عند التبريد الشديد؟", "يتجمد ويتحول إلى جليد"),
        ("ماذا يحدث للماء عند التسخين إلى ١٠٠ درجة؟", "يتبخر ويتحول إلى بخار"),
    ],
    "adaptation": [
        ("كيف يتكيف الجمل مع الصحراء؟", "يخزن الماء ويتحمل الحرارة"),
        ("كيف تتكيف الأسماك مع الماء؟", "الخياشيم للتنفس في الماء"),
    ],
    "energy": [
        ("اذكر شكلين من أشكال الطاقة.", "الطاقة الحركية والطاقة الحرارية"),
        ("ما مصدر الطاقة الرئيسي للأرض؟", "الشمس"),
    ],
    "ecosystem": [
        ("ما هو المنتج في النظام البيئي؟", "النبات الأخضر"),
        ("ما دور المحللات؟", "تحليل بقايا الكائنات وإعادة العناصر للتربة"),
    ],
    "cell": [
        ("ما وظيفة النواة في الخلية؟", "تحتوي المادة الوراثية وتنظم أنشطة الخلية"),
        ("ما وظيفة الغشاء البلازمي؟", "ينظم دخول وخروج المواد"),
        ("اذكر عضواً في الخلية النباتية غير موجود في الحيوانية.", "البلاستيدات الخضراء"),
    ],
    "forces": [
        ("ما وحدة قياس القوة؟", "النيوتن"),
        ("ما اسم القوة التي تعيق الحركة؟", "قوة الاحتكاك"),
    ],
    "heat": [
        ("ما الفرق بين التوصيل والحمل؟", "التوصيل في المواد الصلبة، والحمل في السوائل والغازات"),
        ("اذكر مادة موصلة جيدة للحرارة.", "النحاس"),
    ],
}


def _rng(seed):
    return random.Random(seed)


def gen_addition(rng, grade, n):
    hi = 20 if grade <= 1 else 100
    out = []
    for _ in range(n):
        a, b = rng.randint(1, hi), rng.randint(1, hi)
        out.append({"q": f"{a} + {b} = ...", "a": str(a + b)})
    return out


def gen_subtraction(rng, grade, n):
    hi = 20 if grade <= 1 else 100
    out = []
    for _ in range(n):
        a, b = rng.randint(2, hi), rng.randint(1, hi)
        if b > a:
            a, b = b, a
        out.append({"q": f"{a} − {b} = ...", "a": str(a - b)})
    return out


def gen_multiplication(rng, grade, n):
    out = []
    for _ in range(n):
        if grade <= 2:
            a, b = rng.randint(1, 5), rng.randint(1, 10)
        elif grade == 3:
            a, b = rng.randint(1, 10), rng.randint(1, 10)
        else:
            a, b = rng.randint(11, 99), rng.randint(2, 9)
        out.append({"q": f"{a} × {b} = ...", "a": str(a * b)})
    return out


def gen_division(rng, grade, n):
    out = []
    for _ in range(n):
        b = rng.randint(2, 9)
        q = rng.randint(2, 9 if grade <= 3 else 20)
        r = 0 if grade <= 3 else rng.randint(0, b - 1)
        a = b * q + r
        ans = f"{q}" if r == 0 else f"{q} والباقي {r}"
        out.append({"q": f"{a} ÷ {b} = ...", "a": ans})
    return out


def gen_fractions(rng, grade, n):
    out = []
    for _ in range(n):
        d1, d2 = rng.randint(2, 9), rng.randint(2, 9)
        n1, n2 = rng.randint(1, d1 - 1), rng.randint(1, d2 - 1)
        if grade <= 3:
            out.append({"q": f"اكتب الكسر الذي يمثل {n1} جزءًا من {d1} أجزاء متساوية", "a": f"{n1}/{d1}"})
        elif grade == 4:
            sign = ">" if n1 / d1 > n2 / d2 else ("<" if n1 / d1 < n2 / d2 else "=")
            out.append({"q": f"قارن بين ({n1}/{d1}) و ({n2}/{d2})", "a": sign})
        else:
            s = n1 * d2 + n2 * d1
            d = d1 * d2
            out.append({"q": f"اجمع: ({n1}/{d1}) + ({n2}/{d2})", "a": f"{s}/{d}"})
    return out


def gen_area(rng, grade, n):
    out = []
    for _ in range(n):
        w, h = rng.randint(3, 12), rng.randint(3, 12)
        if grade >= 5 and rng.random() < 0.5:
            b, hh = rng.randint(4, 16), rng.randint(3, 10)
            if b * hh % 2:
                b += 1
            out.append({"q": f"مثلث قاعدته {b} سم وارتفاعه {hh} سم. ما مساحته؟", "a": f"{b * hh // 2} سم²"})
        else:
            out.append({"q": f"مستطيل طوله {w} سم وعرضه {h} سم. ما محيطه ومساحته؟",
                        "a": f"المحيط {2 * (w + h)} سم — المساحة {w * h} سم²"})
    return out


def gen_decimals(rng, grade, n):
    out = []
    for _ in range(n):
        a = round(rng.uniform(1, 50), 1)
        b = round(rng.uniform(1, 50), 1)
        out.append({"q": f"{a} + {b} = ...", "a": f"{round(a + b, 1)}"})
    return out


def gen_percentage(rng, grade, n):
    out = []
    for _ in range(n):
        base = rng.choice([50, 80, 120, 200, 250, 400])
        pct = rng.choice([10, 20, 25, 50, 75])
        out.append({"q": f"ما {pct}% من {base}؟", "a": f"{base * pct // 100}"})
    return out


def gen_ratio(rng, grade, n):
    out = []
    for _ in range(n):
        a, b = rng.randint(1, 6), rng.randint(1, 6)
        k = rng.randint(2, 8)
        out.append({"q": f"إذا كانت النسبة {a} : {b}، فما مقابل {a * k}؟", "a": f"{b * k}"})
    return out


def gen_integers(rng, grade, n):
    out = []
    for _ in range(n):
        a = rng.randint(-20, 20)
        b = rng.randint(-20, 20)
        out.append({"q": f"{a} + ({b}) = ...", "a": str(a + b)})
    return out


def gen_equations(rng, grade, n):
    out = []
    for _ in range(n):
        x = rng.randint(1, 12)
        a = rng.randint(2, 9)
        b = rng.randint(1, 20)
        out.append({"q": f"حل المعادلة: {a}س + {b} = {a * x + b}", "a": f"س = {x}"})
    return out


def gen_shapes(rng, grade, n):
    items = [("ما الشكل الذي له ثلاثة أضلاع؟", "المثلث"),
             ("ما الشكل الذي له أربعة أضلاع متساوية؟", "المربع"),
             ("ما الشكل الذي ليس له أضلاع؟", "الدائرة")]
    rng.shuffle(items)
    return [{"q": q, "a": a} for q, a in items[:n]] if n <= len(items) else \
           [{"q": q, "a": a} for q, a in items] * 1


MATH = {
    "addition": gen_addition, "subtraction": gen_subtraction, "multiplication": gen_multiplication,
    "division": gen_division, "fractions": gen_fractions, "area": gen_area, "decimals": gen_decimals,
    "percentage": gen_percentage, "ratio": gen_ratio, "integers": gen_integers,
    "equations": gen_equations, "shapes": gen_shapes,
}


def bank_items(topic, rng, n):
    items = BANK.get(topic)
    if not items:
        return []
    order = list(items)
    rng.shuffle(order)
    out = []
    for i in range(n):
        q, a = order[i % len(order)]
        out.append({"q": q, "a": a})
    return out


def generate(subject, grade, topic, count, seed):
    rng = _rng(seed)
    if subject == "math":
        fn = MATH.get(topic)
        if not fn:
            raise ValueError(f"UNKNOWN_TOPIC:{topic}")
        return fn(rng, grade, count)
    return bank_items(topic, rng, count)
