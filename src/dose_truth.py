"""
Dose items written by hand from the page images of each DAE leaflet.
Every item is copied exactly as printed on the page. The audit checks
whether each item appears unchanged in the extracted text.

Kinds:
  amount   = number + unit/rate (what to mix, how much)
  interval = how often / how many days
  product  = pesticide, chemical or remedy name
"""

TRUTH = {
    "chili_fruit_borer": [
        ("interval", "১৫ দিন পর"),
        ("interval", "প্রতি ৩ দিনে"),
        ("amount", "এক কেজি মেহগনির বীজ"),
        ("amount", "পাঁচ লিটার পানিতে"),
        ("interval", "চার-পাঁচ দিন"),
        ("amount", "২০ গ্রাম সাবান"),
        ("amount", "পাঁচ গ্রাম সোহাগা"),
        ("interval", "২০ মিনিট"),
        ("amount", "পাঁচ গুণ পানিসহ"),
        ("amount", "শতকরা ১০ ভাগের"),
        ("product", "নিমবিসিডিন"),
        ("product", "ডায়াজিনন"),
        ("product", "সাইপারমেথ্রিন,"),
        ("product", "ডেল্টামেথ্রিন"),
        ("product", "সাইপারমেথ্রিন+প্রপিনোফস"),
        ("product", "স্পিনোস্যাড"),
    ],
    "chili_anthracnose": [
        ("interval", "৫-৮ দিন"),
        ("amount", "প্রতি কেজি বীজে ২.৫ গ্রাম"),
        ("amount", "প্রতি লিটার পানিতে"),
        ("amount", "০.৫ মিলিলিটার"),
        ("interval", "১০ দিন পর পর"),
        ("product", "প্রোভেক্স-২০০"),
        ("product", "ব্যভিস্টিন"),
        ("product", "প্রোপাকোনাজল"),
        ("product", "টিল্ট ২৫০ ইসি"),
    ],
    "chili_mite": [
        ("amount", "১% ইউরিয়া"),
        ("amount", "১০ লিটার পানিতে ১০০ গ্রাম ইউরিয়া"),
        ("interval", "৭ দিন পর ২য় বার"),
        ("amount", "প্রতি ১০ লিটার পানিতে ২০ গ্রাম"),
        ("interval", "৩ দিন পর ২য় বার"),
        ("interval", "৭ দিন পর ৩য় বার"),
        ("product", "থিয়োভিট"),
        ("product", "ক্যালথেন"),
        ("product", "ভার্টিমেক"),
        ("product", "ওমাইট"),
    ],
    "tomato_fruit_borer": [
        ("amount", "বিঘা প্রতি ১৫টি ফাঁদ"),
        ("amount", "হেক্টর প্রতি ১ গ্রাম"),
        ("amount", "১ বাংকার"),
        ("amount", "৮০০-১২০০"),
        ("amount", "০.৪গ্রাম প্রতি লিটার"),
        ("amount", "১মিঃলিঃ প্রতি লিটার"),
        ("amount", "প্রতি লিটার পানিতে ১ গ্রাম"),
        ("product", "ট্রাইকোগ্রামা কাইলোনিজ"),
        ("product", "ব্রাকন হেবিটর"),
        ("product", "ফ্লুবানডায়ামাইড"),
        ("product", "সাইপারমেথ্রিন"),
        ("product", "রিপকর্ড"),
        ("product", "সিমবুশ"),
        ("product", "ইমামেকটিন বেনজোয়েট"),
        ("product", "প্রোক্লেম"),
    ],
    "tomato_anthracnose": [
        ("amount", "প্রতি কেজি বীজের জন্য ২.৫ গ্রাম"),
        ("amount", "(২০%)"),
        ("amount", "(৮%)"),
        ("amount", "১মিলিঃ প্রতি লিটার"),
        ("amount", "২গ্রাম প্রতি লিটার"),
        ("product", "কার্বেন্ডাজিম"),
        ("product", "প্রোভ্যাক্স"),
        ("product", "অ্যাজোক্সিট্রোবিন"),
        ("product", "সাইপ্রোকোনাজোল"),
        ("product", "কপার হাইড্রোক্সাইড"),
    ],
}
