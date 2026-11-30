# Manh Phái Bát Tự — Kho Nghiên Cứu Học Thuật (Obsidian ↔ MkDocs)

Hệ thống hóa học thuật toàn bộ 4 bộ giáo trình Bát Tự Manh Phái (`286-1 Sơ–Trung`, `287-02 Cao Cấp`, `Quỳ Hoa 60 Bài`, `Quỳ Hoa Phi Cung`) đối chiếu kho tư liệu `MenhLy/BatTu`, xây dựng theo kiến trúc **Một nguồn sự thật (Single Source of Truth)** giữa **Obsidian Vault** và **MkDocs Material**.

- **Trang web tra cứu trực tuyến (GitHub Pages):** https://trikien-arch.github.io/BatTu-MP/
- **Nội dung trong kho:**
  - `docs/00` → `05`: Trọn bộ 7 tài liệu hệ thống hóa học thuật đầy đủ (104 trang A4).
  - `docs/chuyen-de/`: 12 ghi chú chuyên đề tra cứu nhanh liên kết chéo `[[Wikilinks]]`.
  - `docs/tags.md`: Trang tổng hợp thẻ phân loại học thuật (A–Z).
  - `docs/tai-lieu.md` & `docs/tai-lieu/`: Thư viện đính kèm trọn bộ 14 file PDF + DOCX (5,84 MB).

## Cách sử dụng cục bộ trên Windows

1. **Mở trong Obsidian:** Chạy `open_obsidian.bat` (hoặc mở thư mục `docs/` bằng chức năng *Open folder as vault* trong Obsidian).
2. **Chạy web tra cứu MkDocs cục bộ (`http://127.0.0.1:8000`):** Nhấp đúp `start_mkdocs.bat`.
3. **Đồng bộ ghi chú mới lên GitHub & cập nhật web online:** Nhấp đúp `sync_github.bat`.

## Cài đặt yêu cầu Python (nếu chạy trên máy mới)

```bash
pip install mkdocs mkdocs-material mkdocs-callouts
mkdocs serve
```
