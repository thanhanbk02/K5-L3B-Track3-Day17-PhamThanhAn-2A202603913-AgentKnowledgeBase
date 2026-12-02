# Báo cáo Lab Day 17 — Agent Knowledge Base

**Họ tên:** Phạm Thanh An · **MSSV:** 2A202603913 · **Provider / model:** `LLM_PROVIDER=openai` trỏ Ollama local, `MODEL_STRONG=qwen2.5:7b`, `MODEL_FAST=qwen2.5:7b`, `WORKERS=1`, không bật embedding. Cửa sổ Ollama khi chạy là 16.384 token. Giá trong `.env` là 0/0 USD mỗi triệu token.

## 0. Đọc repo (mục 0.1)

1. Các hệ thống có retrieval dùng chung `generate()`. `closed_book` không có context và dùng prompt khác. `run_one()` chốt usage trước judge. Token các worker được `imap()` cộng vào thread gọi qua `_merge()`. Cache hit vẫn tính token và latency gốc.
2. Trang có `url`, `title`, `section`, `prev`, `next`, `links`, `symbols`, `slug`, `markdown`. `next` → `NEXT`, `links` → `LINKS_TO` và `follow_links`, `symbols` → `MENTIONS` / `MEMBER_OF`.
3. 25 câu: single_hop 13, multi_hop 4, cross_component 3, aggregation 2, conflict 1, unanswerable 2. Dự đoán flat thua câu mâu thuẫn và câu hai trang. Mục 7: q11 flat recall 100% nhưng 0,5 điểm; multi_hop flat 62%, agentic 75%.

## 1. Khám phá corpus

110 trang. Dài nhất `graph-nexus-timeline-js-api` (41.246 ký tự), ngắn nhất `examples-teammessages` (105 ký tự). 16 cặp gần trùng, toàn bộ là timeline-react trỏ về timeline-js. Symbol gặp ở nhiều trang nhất: `Chart.load` 12, `Chart.layout` 10, `Chart.foreground` 8.

| Section | Số trang | Section | Số trang |
|---|---:|---|---:|
| timeline-js | 24 | best-practices | 7 |
| timeline-react | 21 | integrations | 6 |
| examples | 13 | about | 5 |
| features | 12 | graph-nexus | 3 |
| installing | 10 | site | 1 |
| basics | 8 | | |

Retrieval theo chunk khó vì `Chart.load` xuất hiện ở 12 trang, q09 cần hai trang gold nhưng top-6 chỉ thấy 1/2, và mâu thuẫn PDF nằm trên các trang khác nhau.

## 2. Chunking, BM25, flat RAG

Heading cắt 110 trang thành 808 chunk; fixed thành 499 chunk. BM25 `k1=1,5`, `b=0,75`, không embedding, top-6 chunk. Mẫu 6 câu chọn theo loại, không chọn theo gold.

| Câu | Loại | Gold trong top-6 fixed | Gold trong top-6 heading |
|---|---|---:|---:|
| q01 | single_hop | 1/1 | 1/1 |
| q02 | single_hop | 1/1 | 1/1 |
| q06 | multi_hop | 2/2 | 2/2 |
| q07 | aggregation | 1/1 | 1/1 |
| q09 | cross_component | 1/2 | 1/2 |
| q11 | conflict | 2/3 | 3/3 |

Ít nhất một trang gold: cả hai 6/6. Đủ mọi trang gold: fixed 4/6, heading 5/6. Mean page recall 86% và 92%. Heading thắng q11 vì đưa `PDF Export > Introduction` vào chunk thứ 6; fixed thiếu `graph-nexus-features-pdf-export`.

Breadcrumb `Title > H2 > H3` nằm trong `text` nên tên mục tham gia BM25, không chỉ nằm ở metadata. Tokenizer tách `setMapMode` thành `set`, `map`, `mode` và `setmapmode`, nên câu hỏi viết thường vẫn khớp tên API. Đây là mẫu 6 câu, không phải cả bộ 25.

## 3. Agentic loop

Trace lưu ở `out/stage7_traces.json`. Judge là cùng `qwen2.5:7b`.

| Câu | Số bước | Chuỗi hành động | Dừng vì |
|---|---:|---|---|
| q01 | 1 | `answer` | Judge đánh dấu sufficient |
| q10 | 1 | `search` thêm, 0 chunk mới | Kẹt, không phải `follow_links` |
| q14 | 2 | `search`, rồi `search` lặp | Lần hai không thêm bằng chứng |
| q24 | 3 | hai `search`, lần ba lặp | Kẹt; câu trả lời từ chối |

Trong bốn câu này judge không gọi `follow_links` hay `open_page`. q10 đã có đoạn 3D view sau search đầu, nhưng judge vẫn đòi search mới và dừng vì không có id mới. q24 hết bằng chứng về giá license và generator viết đúng câu từ chối.

Trên cả 25 câu, agentic trung bình 2,5 lời gọi và 2.345 / 103 token, so với flat 1,0 lời gọi và 1.006 / 51 token. Thêm khoảng 1,5 lời gọi và 1.339 token vào mỗi câu. Accuracy 78% so với 76%.

## 4. Compiled wiki

Compiler ghi 19 dòng `CONFLICT` trong `data/wiki/_lint.md`. Nhiều dòng gộp hai ý không thật sự trái nhau. Mâu thuẫn kiểm được trên trang gốc là PDF:

- `graph-nexus-features-pdf-export`: "None. The PDF writer is built into Nexus, so there is nothing extra to install."
- `graph-nexus-about-security`: "Using PDF chart export requires importing PDFKit and optionally SVG-to-PDFKit."
- `graph-nexus-integrations-third-party-libraries`: "PDF export uses PDFKit and can also use SVG-to-PDFKit."

Dòng lint gần nhất là mục `dependencies-security`, nhưng nó trích security với trang plain JavaScript, không trích đúng cặp ba trang trên. Index wiki: 129 lời gọi, 159.947 token vào, 22.151 token ra, 1.410,3 giây LLM, 0 USD.

## 5. Knowledge graph

Bản đầy đủ: 1.145 node, 3.310 cạnh. `out/index_costs.json` ghi 108 lời gọi, 116.344 / 47.592 token, 1.324,9 giây. Hai trang đã trích ở lần smoke trước nên không nằm trong 108 lời gọi này; triple của chúng vẫn có trong đồ thị.

| Nhóm | Số lượng | Lớp |
|---|---:|---|
| Page 110, Section 11, Symbol 266, Object 11 | 398 node | deterministic |
| MENTIONS 434, LINKS_TO 347, MEMBER_OF 256, IN_SECTION 110, NEXT 95 | 1.242 cạnh | deterministic |
| Feature, Method, Option, Event, Library, Mode, Component, Value | 747 node | llm |
| REQUIRES 276, CONFIGURED_BY 179, DEFAULT_IS 73, PART_OF 61, và 4 quan hệ còn lại | 705 cạnh | llm |
| MENTIONED_IN 997, RELATED 366 | 1.363 cạnh | derived |

Trên 108 trang có log lọc: 710 triple đề xuất, giữ 692, loại 9 vì sai quan hệ (1,3%) và 9 vì evidence không có trong trang (1,3%).

Ba triple đúng evidence: `Nexus -REQUIRES-> PDFKit`, `Nexus -REQUIRES-> Leaflet` (trang security), và `chart.map().show -REQUIRES-> Leaflet.js loaded` (trang map mode).

Một triple sai lọt lọc: `view3d option -DEFAULT_IS-> true` từ `graph-nexus-features-3d-view`. Evidence là "view3d can be an object instead of `true`", đủ từ trùng nên `evidence_ok` nhận, nhưng câu đó không nói `true` là mặc định.

## 6. GraphRAG

q11, không sinh câu trả lời lại, chỉ xem subgraph (`out/stage10_probe.json`):

- Flat top-6 trang: third-party libraries, security, architecture, trang chủ, chart export, PDF export. Đủ 3 trang gold.
- Đoạn văn GraphRAG: PDF export, security, architecture, time bar, events, API. Có PDF export và security, thiếu third-party libraries dù trang này là seed. Seed còn có `ent:party` vì nhãn một từ khớp bên trong `third-party`.
- Có hub cutoff: 110 node / 172 cạnh. Bỏ cutoff: 233 node / 421 cạnh. Chưa chạy lại câu trả lời nên không kết luận chất lượng câu trả lời, chỉ thấy subgraph lớn hơn khoảng hai lần.

q10 thì ngược lại: flat top-6 không có trang map mode (recall đoạn văn sau này 0,5), GraphRAG đưa cả `graph-nexus-features-3d-view` và `graph-nexus-basics-map-mode` vào đoạn văn (recall 1,0) nhưng câu trả lời vẫn là "The documentation does not cover this." và bị chấm 0.

## 7. Benchmark

25 câu, một lần, judge cùng `qwen2.5:7b`, phí judge không tính. Bảng từ `out/benchmark.md`:

| system | accuracy | gold-page recall | latency (s) | LLM calls | tokens in / out | cost / q (USD) | errors |
|---|---|---|---|---|---|---|---|
| closed_book | 34% | 0% | 4,66 | 1,0 | 52 / 60 | 0 | 0 |
| flat | 76% | 93% | 7,07 | 1,0 | 1.006 / 51 | 0 | 0 |
| agentic | 78% | 92% | 11,89 | 2,5 | 2.345 / 103 | 0 | 0 |
| wiki | 40% | 95% | 5,97 | 1,0 | 816 / 39 | 0 | 0 |
| graph | 66% | 78% | 13,85 | 1,0 | 2.656 / 50 | 0 | 0 |
| hybrid | 68% | 98% | 10,85 | 1,0 | 2.806 / 52 | 0 | 0 |

Theo loại câu, hệ thống cao nhất: `single_hop` agentic 85% (flat và graph cùng 81%); `multi_hop` agentic 75% (flat 62%); `cross_component` flat, agentic và hybrid cùng 67%; `aggregation` flat và wiki 75%; `conflict` cả sáu hệ thống 50% vì chỉ có q11; `unanswerable` mọi hệ thống có retrieval 100%, closed_book 0%.

Recall không suy ra accuracy. q10 flat recall 0,5 nhưng điểm 1: câu trả lời đúng "map mode luôn 2D, `view3d` bị bỏ qua" dù thiếu trang map mode. q10 graph recall 1,0 nhưng điểm 0 vì từ chối. q11 flat recall 1,0, điểm 0,5: context có cả ba trang gold nhưng câu trả lời chỉ nói cần PDFKit, không nêu trang PDF export bảo writer gắn sẵn.

Hòa vốn tính bằng token vào cộng token ra, vì USD đang là 0. Flat mỗi câu 1.057 token. Wiki mỗi câu 855 token, tiết kiệm 202 token, nhưng index tốn 182.098 token, tức khoảng 902 câu mới hòa token. Thời gian LLM index 1.410 giây, mỗi câu wiki nhanh hơn flat 1,1 giây, tức khoảng 1.280 câu mới hòa thời gian. Graph và hybrid mỗi câu tốn nhiều token hơn flat (2.706 và 2.858) và chậm hơn, nên không hòa vốn. Accuracy wiki 40% so với flat 76%, nên tiết kiệm token không bù chất lượng.

Kiểm tra tay 5 câu, đồng ý judge 4/5:

| Câu | Hệ thống | Điểm judge | Kết luận tay |
|---|---|---:|---|
| q02 | flat | 1 | Đồng ý: `GraphNexus.mode("canvas")` trước khi tạo chart |
| q10 | flat | 1 | Đồng ý, dù recall chỉ 0,5 |
| q10 | graph | 0 | Đồng ý: context đủ trang nhưng câu trả lời từ chối |
| q11 | flat | 0,5 | Đồng ý: chỉ chọn phía PDFKit |
| q21 | wiki | 1 | Không đồng ý: câu trả lời là "does not cover this" trong khi tài liệu có danh sách ngôn ngữ WebGL không hỗ trợ |

Judge cùng model với generator có thể cho điểm cao khi câu dài và có citation, và có thể không ổn định với câu từ chối: q10 wiki từ chối bị chấm 0, q21 wiki từ chối bị chấm 1.

Bootstrap ghép cặp theo câu, 1.000 lần có hoàn lại, seed `20261202`, hiệu accuracy so với flat, phân vị 2,5% và 97,5%: agentic +2 điểm, khoảng (−8; +12) chứa 0; graph −10 điểm, (−24; +2) chứa 0; hybrid −8 điểm, (−18; 0) chạm 0; wiki −36 điểm, (−52; −20) không chứa 0. Với 25 câu và một lần chạy, chỉ wiki kém flat một cách rõ trên mẫu này. Nhóm `multi_hop + cross_component + conflict` (8 câu): flat 62,5%, agentic 68,8%, hybrid 56,2%, graph 43,8%. Graph và hybrid không hơn flat 15 điểm nên không rơi vào điều kiện bonus.

Giới hạn: 25 câu, một lần, một model 7B, giá token là placeholder 0, judge cùng họ với generator. Hai trang graph trích ở smoke test không nằm trong 108 lời gọi của `index_costs.json`.

## 8. Khuyến nghị

Với một bộ tài liệu SDK thật, tôi sẽ chọn flat RAG theo heading và BM25 làm mặc định. Trên corpus này nó đạt 76% accuracy, 93% gold-page recall, một lời gọi và khoảng 1.000 token vào, không tốn index. Agentic chỉ đáng bật cho câu nhiều bước: `multi_hop` nhích từ 62% lên 75%, nhưng trung bình thêm 1,5 lời gọi và khoảng tin cậy của +2 điểm trên cả 25 câu vẫn chứa 0. Tôi sẽ không biên dịch wiki hay dựng graph trước khi có bộ câu lớn hơn: wiki recall 95% mà accuracy 40%, graph tốn hơn 1.300 giây index rồi vẫn chậm và thấp hơn flat. Việc cần sửa trước khi thêm đồ thị là bắt câu trả lời nêu `CONFLICT` khi hai trang gold trái nhau, như q11 đang dừng ở 0,5 điểm dù retrieval đã đủ trang.
