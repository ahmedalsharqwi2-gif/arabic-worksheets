"""Fixed scope table for arabic-worksheets.

This is a table written into the repository, not an official Ministry of
Education document and not a claim to follow one. Each entry names a topic and
the generator that produces it, so a worksheet for "grade 4 maths, fractions"
always draws from the same fixed set of skills.
"""

SCOPE = {
    ("math", 1): [("addition", "الجمع حتى ٢٠"), ("subtraction", "الطرح حتى ٢٠"), ("shapes", "الأشكال الهندسية")],
    ("math", 2): [("addition", "الجمع حتى ١٠٠"), ("subtraction", "الطرح حتى ١٠٠"), ("multiplication", "جدول الضرب حتى ٥")],
    ("math", 3): [("multiplication", "جدول الضرب"), ("division", "القسمة البسيطة"), ("fractions", "الكسور البسيطة")],
    ("math", 4): [("multiplication", "الضرب في عدد من رقمين"), ("division", "القسمة مع باقٍ"), ("fractions", "مقارنة الكسور"), ("area", "المحيط والمساحة")],
    ("math", 5): [("fractions", "جمع وطرح الكسور"), ("decimals", "الأعداد العشرية"), ("percentage", "النسبة المئوية"), ("area", "مساحة المستطيل والمثلث")],
    ("math", 6): [("percentage", "النسبة المئوية"), ("ratio", "النسبة والتناسب"), ("integers", "الأعداد الصحيحة"), ("equations", "معادلات من درجة أولى")],
    ("arabic", 3): [("hamza", "الهمزة في أول الكلمة"), ("plural", "المفرد والجمع"), ("opposites", "الأضداد")],
    ("arabic", 4): [("hamza", "همزة القطع وهمزة الوصل"), ("plural", "جمع المذكر والمؤنث السالم"), ("sentence", "المبتدأ والخبر"), ("opposites", "الأضداد")],
    ("arabic", 5): [("sentence", "الفعل والفاعل"), ("plural", "جمع التكسير"), ("spelling", "التاء المربوطة والمفتوحة")],
    ("arabic", 6): [("sentence", "كان وأخواتها"), ("object", "المفعول به"), ("plural", "جمع التكسير"), ("spelling", "الألف اللينة")],
    ("science", 4): [("body", "أجهزة جسم الإنسان"), ("matter", "حالات المادة"), ("adaptation", "تكيّف الكائنات")],
    ("science", 5): [("matter", "التحولات الفيزيائية"), ("energy", "أشكال الطاقة"), ("ecosystem", "النظام البيئي")],
    ("science", 6): [("cell", "الخلية ووظائفها"), ("forces", "القوى والحركة"), ("heat", "التوصيل الحراري")],
}

SUBJECTS_AR = {"math": "الرياضيات", "arabic": "اللغة العربية", "science": "العلوم"}
GRADES = sorted({g for (_, g) in SCOPE})
