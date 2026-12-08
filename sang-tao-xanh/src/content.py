"""Content for the Không gian Sáng tạo xanh page.

Text is transcribed from the six infographics in `ảnh inforgraphic/`.
Lantern materials are compiled from its steps (the infographic has no materials panel).
"""

LIVE = "https://sites.google.com/view/thuvienhoatietkhkt/"
LINKS = {
    "home": LIVE + "trang-ch%E1%BB%A7",
    "library": LIVE + "th%C6%B0-vi%E1%BB%87n/th%C6%B0-vi%E1%BB%87n",
    "community": LIVE + "g%C3%B3c-chia-s%E1%BA%BB",
}

# Material filter chips (id -> label)
TAGS = {
    "carton": "Bìa carton cũ",
    "paper": "Giấy màu",
    "bottle": "Chai nhựa",
    "wood": "Que gỗ hoặc tre",
    "beads": "Tua rua và hạt",
    "paint": "Màu vẽ và cọ",
}

# Motif library: code -> (source file in mockup-assets/patterns, alt text)
MOTIFS = {
    "BB-001": "Họa tiết bát bửu: bình bút cổ chạm vàng trên nền đỏ sẫm",
    "BB-008": "Họa tiết bát bửu: lá sen chạm vàng",
    "DV-001": "Họa tiết động vật: chim phượng chạm nổi trong khung tròn",
    "DV-004": "Họa tiết động vật: đầu rồng thếp vàng",
    "DV-005": "Họa tiết động vật: vòng chữ thọ và lá cuộn",
    "DV-008": "Họa tiết động vật: rồng cuộn trên nền đỏ",
    "KH-002": "Họa tiết kết hợp: vòng chữ thọ khảm sành sứ",
    "KH-005": "Họa tiết kết hợp: rồng và sóng nước trên đỉnh đồng",
    "TN-004": "Họa tiết hiện tượng tự nhiên: mây cuộn màu xanh lam",
    "TV-002": "Họa tiết thực vật: hai quả đào và hoa trên nền vàng",
    "TV-005": "Họa tiết thực vật: hoa chạm nổi trên tấm đồng",
}

# The five library groups shown near the bottom: (name, code prefix, sample motif)
GROUPS = [
    ("Họa tiết bát bửu", "BB", "BB-001"),
    ("Họa tiết động vật", "DV", "DV-008"),
    ("Họa tiết hiện tượng tự nhiên", "TN", "TN-004"),
    ("Họa tiết kết hợp", "KH", "KH-002"),
    ("Họa tiết thực vật", "TV", "TV-002"),
]

CUT_NOTE = "Dùng dao rọc cẩn thận và cắt trên tấm lót. Nhờ thầy cô hoặc người lớn hỗ trợ nếu cần."
BOTTLE_NOTE = "Cạnh chai nhựa vừa cắt rất sắc. Nhờ thầy cô hoặc người lớn cắt giúp, rồi mài nhẵn mép bằng giấy nhám hoặc dán băng keo lên mép."
SCISSORS_NOTE = "Dùng kéo cẩn thận khi cắt giấy và que. Nhờ thầy cô hoặc người lớn hỗ trợ nếu cần."
WOOD_NOTE = "Que gỗ có thể có dăm. Cắt cẩn thận, mài nhẵn trước khi cài lên tóc và nhờ người lớn hỗ trợ nếu cần."

GUIDES = [
    {
        "key": "puzzle",
        "short": "Ghép hình",
        "title": "Bảng ghép hình tái chế",
        "sub": "Họa tiết thời Nguyễn",
        "tagline": "Gìn giữ di sản, lan tỏa sáng tạo",
        "file": "Hướng Dẫn Ghép Hình Họa Tiết Nguyễn.png",
        "alt": "Bảng ghép hình có họa tiết mây nhiều màu và ảnh họa tiết, đặt trên giá gỗ",
        "tags": ["carton"],
        "materials": ["Bìa carton cũ", "Họa tiết (in hoặc vẽ)", "Keo dán", "Kéo, dao rọc", "Bút vẽ trang trí"],
        "safety": CUT_NOTE,
        "steps": [
            ("Chọn họa tiết", "Chọn mẫu họa tiết thời Nguyễn phù hợp (ví dụ: BB-001, DV-001)."),
            ("In hoặc vẽ lại", "In họa tiết hoặc vẽ lại với kích thước phù hợp."),
            ("Tạo mảnh ghép", "Dán lên bìa, vẽ đường ghép và cắt theo nét."),
            ("Lắp ráp", "Sắp xếp các mảnh ghép và hoàn thiện bức tranh."),
            ("Trang trí viền", "Dán viền trang trí để tăng thẩm mỹ."),
            ("Thành phẩm", "Bảng ghép hình đậm chất di sản!"),
        ],
        "tips_title": "Ưu điểm",
        "tips": ["Tái chế vật liệu cũ", "Giữ gìn họa tiết truyền thống", "Phát triển trí tuệ và thẩm mỹ"],
        "closing": "Biến di sản thành niềm vui sáng tạo!",
        "motifs": ["BB-001", "DV-001", "KH-005"],
    },
    {
        "key": "pen",
        "short": "Hộp bút",
        "title": "Hộp đựng bút tái chế",
        "sub": "Họa tiết phượng vũ thời Nguyễn",
        "tagline": "Biến rác thải thành tác phẩm nghệ thuật!",
        "file": "Hộp Đựng Bút Tái Chế Họa Tiết Nguyễn.png",
        "alt": "Hộp đựng bút nền đen vẽ họa tiết phượng vàng, đỏ và xanh, cắm nhiều bút",
        "tags": ["bottle", "paint"],
        "materials": ["Chai nhựa (tái chế)", "Màu acrylic (đen, vàng, đỏ, xanh…)", "Cọ vẽ", "Keo dán (nếu cần)", "Kéo", "Giấy nhám (nếu cần)"],
        "safety": BOTTLE_NOTE,
        "steps": [
            ("Chuẩn bị chai", "Rửa sạch, lau khô và cắt theo chiều cao mong muốn."),
            ("Sơn nền", "Phủ một lớp sơn đen (hoặc màu tối) để làm nền."),
            ("Vẽ họa tiết", "Dùng cọ vẽ các nét họa văn theo họa tiết thời Nguyễn."),
            ("Tô màu", "Tô màu theo từng lớp, tạo chiều sâu cho họa tiết."),
            ("Hoàn thiện", "Thêm họa tiết phụ, viền vàng và để khô hoàn toàn."),
            ("Thành phẩm", "Hộp đựng bút tái chế mang đậm dấu ấn thời Nguyễn!"),
        ],
        "tips_title": "Mẹo nhỏ",
        "tips": [
            "Dùng màu acrylic để màu bền và đẹp hơn.",
            "Có thể dùng giấy nhám làm nhám bề mặt, giúp màu bám tốt.",
            "Tham khảo thêm các họa tiết cung đình để trang trí phong phú hơn!",
        ],
        "closing": "Lan tỏa văn hóa Việt qua những sản phẩm sáng tạo xanh!",
        "motifs": ["DV-001", "DV-004", "DV-008"],
    },
    {
        "key": "lantern",
        "short": "Đèn lồng",
        "title": "Đèn lồng họa tiết truyền thống",
        "sub": "Tinh hoa văn hóa Việt trong ánh sáng lung linh",
        "tagline": "Bốn chặng chính: làm khung, chuẩn bị họa tiết, dán giấy, hoàn thiện",
        "file": "Hướng dẫn làm đèn lồng truyền thống Việt Nam.png",
        "alt": "Đèn lồng khung gỗ vuông, giấy vàng dán họa tiết chữ thọ và hoa lá, treo tua rua đỏ",
        "tags": ["wood", "paper", "beads"],
        "materials": ["Que gỗ hoặc tre", "Giấy mờ màu vàng", "Họa tiết in hoặc vẽ", "Kéo", "Keo hoặc hồ dán", "Bút hoặc sơn để tô viền", "Quai treo, tua rua"],
        "safety": SCISSORS_NOTE,
        "steps": [
            ("Làm khung đèn", "Dựng khung gỗ, tre hình vuông."),
            ("Chuẩn bị họa tiết", "In hoặc vẽ họa tiết theo mẫu."),
            ("Cắt họa tiết", "Cắt các chi tiết họa tiết."),
            ("Dán giấy nền", "Dán giấy mờ màu vàng lên khung."),
            ("Dán họa tiết", "Dán các họa tiết lên mặt đèn."),
            ("Hoàn thiện", "Sơn viền, chỉnh chi tiết."),
            ("Thêm phụ kiện", "Gắn quai treo, tua rua."),
            ("Thành phẩm", "Đèn lồng họa tiết truyền thống hoàn chỉnh!"),
        ],
        "tips_title": None,
        "tips": [],
        "closing": "",
        "motifs": ["DV-005", "KH-002", "TV-005"],
    },
    {
        "key": "keychain",
        "short": "Móc khóa",
        "title": "Móc khóa tái chế",
        "sub": "Hoa văn thời Nguyễn",
        "tagline": "Nhỏ xinh, đậm chất di sản",
        "file": "Hướng dẫn làm móc khóa hoa văn Nguyễn.png",
        "alt": "Năm chiếc móc khóa hình hoa sen, chữ thọ và mây treo trên giá gỗ, mỗi chiếc có tua rua",
        "tags": ["paper", "beads"],
        "materials": ["Giấy bìa, giấy màu", "Kéo, dao rọc", "Keo dán", "Dây tua rua, hạt trang trí", "Khoen móc khóa"],
        "safety": CUT_NOTE,
        "steps": [
            ("Chọn họa tiết", "Chọn họa tiết phù hợp từ thư viện."),
            ("In hoặc vẽ lại", "In hoặc vẽ họa tiết và cắt theo đường viền."),
            ("Chuẩn bị chi tiết", "Chuẩn bị thêm hạt, dây tua rua."),
            ("Lắp ráp", "Gắn họa tiết với hạt và dây tua rua."),
            ("Gắn móc khóa", "Lắp khoen móc khóa phía trên."),
            ("Hoàn thiện", "Kiểm tra và chỉnh sửa cho chắc chắn."),
            ("Thành phẩm", "Móc khóa hoa văn Nguyễn: tái sinh di sản!"),
        ],
        "tips_title": "Mẹo nhỏ",
        "tips": [
            "Dùng giấy màu thanh nhã, hài hòa.",
            "Có thể kết hợp nhiều họa tiết: mây, hoa, chữ cổ.",
            "Tận dụng vật liệu cũ để bảo vệ môi trường.",
        ],
        "closing": "",
        "motifs": ["KH-002", "TV-005", "TN-004"],
    },
    {
        "key": "fan",
        "short": "Quạt tay",
        "title": "Quạt tay tái chế",
        "sub": "Hoa văn cung đình thời Nguyễn",
        "tagline": "Gìn giữ di sản, lan tỏa sáng tạo",
        "file": "Hướng dẫn làm quạt tay họa tiết cung đình.png",
        "alt": "Quạt tay có rồng vàng giữa nền đỏ, viền mây và hoa sen, cán quạt gắn tua rua đỏ",
        "tags": ["carton", "paper", "beads"],
        "materials": ["Bìa carton cũ", "Giấy màu, giấy in họa tiết", "Kéo, dao rọc", "Keo dán", "Dây tua rua, hạt trang trí"],
        "safety": CUT_NOTE,
        "steps": [
            ("Chọn họa tiết", "Lựa chọn họa tiết rồng, mây hoặc hoa sen từ thư viện."),
            ("In hoặc vẽ lại", "In họa tiết với kích thước phù hợp hoặc vẽ lại."),
            ("Tạo thân quạt", "Vẽ hình quạt lên bìa carton, rọc theo đường nét."),
            ("Dán họa tiết", "Dán họa tiết lên thân quạt, phối hợp màu sắc hài hòa."),
            ("Trang trí hoàn thiện", "Trang trí cán quạt bằng họa tiết và gắn tua rua."),
            ("Thành phẩm", "Hoàn thành quạt tay tái chế đậm dấu ấn di sản!"),
        ],
        "tips_title": "Ưu điểm",
        "tips": ["Tái chế vật liệu cũ", "Giữ gìn họa tiết truyền thống", "Sản phẩm đẹp, ý nghĩa"],
        "closing": "Cùng nhau bảo tồn di sản bằng hành động nhỏ nhất!",
        "motifs": ["DV-008", "TN-004", "TV-005"],
    },
    {
        "key": "hairpin",
        "short": "Trâm cài",
        "title": "Trâm cài tóc tái chế",
        "sub": "Dấu ấn hoa văn thời Nguyễn",
        "tagline": "Gìn giữ di sản, lan tỏa sáng tạo",
        "file": "Hướng dẫn làm trâm cài tóc tái chế.png",
        "alt": "Trâm cài tóc bằng que gỗ, đầu trâm hình hoa sen và lá xanh, gắn hạt trai và tua rua xanh",
        "tags": ["wood", "paper", "beads"],
        "materials": ["Que kem gỗ, que gỗ nhỏ", "Giấy màu (in họa tiết)", "Keo dán", "Kéo", "Giấy nhám", "Hạt trang trí (tùy chọn)"],
        "safety": WOOD_NOTE,
        "steps": [
            ("Chọn họa tiết", "Lựa chọn họa tiết hoa văn thời Nguyễn phù hợp."),
            ("In hoặc vẽ lại", "In mẫu hoặc tự vẽ họa tiết với kích thước vừa phải."),
            ("Tạo hình trâm", "Dán họa tiết lên que gỗ, cắt theo đường nét và mài nhẵn."),
            ("Trang trí họa tiết", "Dùng giấy màu để trang trí và làm nổi họa tiết."),
            ("Gắn phụ kiện", "Gắn hạt trai, tua rua (tùy chọn)."),
            ("Hoàn thiện sản phẩm", "Kiểm tra, chỉnh sửa và hoàn thành trâm cài tóc!"),
        ],
        "tips_title": "Mẹo nhỏ",
        "tips": [
            "Chọn họa tiết đơn giản, dễ cắt.",
            "Dùng giấy màu nổi bật để tạo điểm nhấn.",
            "Mài nhẵn que gỗ để tránh dăm, đảm bảo an toàn khi sử dụng.",
        ],
        "closing": "Cùng biến hoa văn di sản thành món đồ xinh xắn và thân thiện với môi trường!",
        "motifs": ["TV-002", "BB-008", "TV-005"],
    },
]
