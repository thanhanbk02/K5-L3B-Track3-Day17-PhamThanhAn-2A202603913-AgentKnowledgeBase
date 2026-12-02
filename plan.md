# Kế hoạch thực hiện lab Agent Knowledge Base

Cập nhật: 2026-12-02.

## 1. Mục tiêu chung

Hoàn thiện và so sánh 6 hệ thống `closed_book`, `flat`, `agentic`, `wiki`, `graph`, `hybrid` trên cùng corpus 110 trang và bộ 25 câu hỏi của lab.

Mục tiêu không phải chứng minh hệ thống phức tạp nhất luôn tốt nhất, mà giải thích bằng kết quả thực nghiệm: **khi nào flat RAG là đủ, khi nào agentic/wiki/graph đáng với chi phí chuẩn bị và truy vấn**.

## 2. Cách phối hợp

Mỗi chặng thực hiện theo trình tự:

1. Làm rõ mục tiêu và khái niệm bằng ví dụ nhỏ.
2. Đọc các file liên quan, xác định đầu vào, đầu ra và phần đã được cung cấp.
3. Thảo luận cách làm, các trường hợp biên và gợi ý thuật toán.
4. Người học tự viết các hàm TODO; trợ lý giải thích, gợi ý và review code.
5. Chạy kiểm tra nhỏ, đọc lỗi và giải thích kết quả.
6. Người học ghi lại bằng chứng và nhận xét của mình để phục vụ báo cáo; trợ lý cập nhật kết quả thực hiện vào `plan.md` trước khi dừng hoặc chuyển chặng.

**Ngoại lệ cho Chặng 4–6 — 2026-12-02:** sau khi `AGENTS.md` bỏ quy tắc cấm viết thân TODO, người học yêu cầu trợ lý triển khai trực tiếp Chặng 4, rồi làm tiếp Chặng 5 và Chặng 6. Trợ lý thực hiện TODO 2a–2c theo các yêu cầu này; không ghi nhận đây là code người học tự viết hoặc người học đã xác nhận hiểu thuật toán. Cách phối hợp mặc định của các chặng khác và yêu cầu tự viết phân tích báo cáo không thay đổi.

**Nguyên tắc:** làm đến đâu hiểu đến đó; chưa chuyển sang chạy hàng loạt khi kiểm tra nhỏ chưa ổn.

**Quy tắc cập nhật tiến độ:** sau mỗi bước có kết quả đáng ghi nhận, cập nhật ngay trong chặng tương ứng, không đợi hoàn thành cả chặng. Mỗi lần ghi rõ ngày, việc đã làm, tệp liên quan, phép kiểm tra và kết quả, việc còn vướng, cùng bước tiếp theo. Chỉ đánh dấu hoàn thành khi đã có bằng chứng kiểm tra; không ghi thao tác dự kiến thành kết quả đã thực hiện.

## 3. Trạng thái hiện tại

- Đã thiết lập môi trường Python và các thư viện cần thiết; `check_setup.py` đã chạy thành công.
- Đã cấu hình Ollama local với `qwen2.5:7b` cho cả `MODEL_STRONG` và `MODEL_FAST`.
- Dùng `WORKERS=1`; tạm tắt embedding để tập trung vào BM25 trước.
- Đã gọi thành công qua `llm.chat()`, kiểm tra JSON, ghi nhận token và giới hạn đầu ra 1 token.
- Đã xử lý tham số giới hạn token dành cho Ollama; kết nối local dùng giá trị xác thực giữ chỗ, không dùng key cloud đã lưu.
- Chi phí API local được đặt bằng 0; con số này không tính điện, phần cứng và thời gian chạy.
- Đã triển khai và kiểm tra TODO 2a (`heading_chunks()`) trong phiên tiếp tục Chặng 4: test riêng đạt, 22 kiểm tra biên đạt và đã kiểm tra đầu ra trên 110 trang. Chưa chạy benchmark đầy đủ hoặc triển khai các TODO của chặng sau trong phiên này.
- Kết quả test ban đầu đã ghi nhận: **3 đạt, 17 lỗi**. Trong đó 16 lỗi liên quan TODO và một test đối chiếu trang nguồn kỳ vọng với corpus thất bại. Nguyên nhân test đối chiếu chưa được xác định; cần chẩn đoán ở Chặng 3, không mặc định sửa dữ liệu để làm test qua.
- Chặng 2 đang thực hiện: đã đọc các file nền tảng, đối chiếu luồng benchmark và kiểm tra offline cơ chế cache/usage; chờ người học giải thích lại trước khi đánh dấu hoàn thành.
- Ở mốc chuẩn bị Chặng 4 ngày 2026-12-02, test riêng từng thất bại do `heading_chunks()` còn là TODO. Sau triển khai, test này đã đạt; không dùng kết quả cũ để mô tả code hiện tại. Chặng 2 và Chặng 3 không được tự động coi là hoàn thành khi chuyển trọng tâm sang Chặng 4.
- Phiên tiếp tục cùng ngày: sau thay đổi `AGENTS.md` và yêu cầu trực tiếp của người học, trợ lý đã triển khai, kiểm thử và hoàn thành Chặng 4 về code/kiểm tra offline. Corpus tạo 808 heading chunk; 489 code block được giữ nguyên trong từng chunk; có 2 body vượt mục tiêu 2.000 ký tự vì không có điểm ngắt an toàn.
- Chặng 5 đã xong phần triển khai/kiểm thử: `BM25.scores()` đạt 4 test có sẵn liên quan, 19 kiểm tra biên và 200 đối chiếu ngẫu nhiên với công thức độc lập; đã quan sát top-k trên 3 truy vấn của corpus với embedding tắt. Chặng vẫn chờ người học tự giải thích được thứ hạng theo tiêu chí; RRF chưa được triển khai ở mốc dừng Chặng 5.
- Chặng 6 đang thực hiện: đã triển khai `rrf()`, đạt 5 test có sẵn, 20 kiểm tra offline bổ sung và 200 đối chiếu RRF độc lập; đã có bảng fixed/heading trên 6 câu. Phần thử Flat RAG thật với Ollama local còn chờ thực hiện; chưa ghi nhận phép thử đó là đã đạt.

| Chặng | Nội dung | Trạng thái |
|---|---|---|
| 1 | Thiết lập môi trường và kết nối LLM | Đã hoàn thành |
| 2 | Đọc cấu trúc repo và luồng xử lý | Đang thực hiện — chờ xác nhận hiểu bài |
| 3 | Khảo sát corpus và kiểm tra dữ liệu | Chưa bắt đầu |
| 4 | Chia tài liệu theo heading | Đã hoàn thành — code và kiểm tra offline |
| 5 | Tìm kiếm bằng BM25 | Code/test đạt — chờ xác nhận hiểu bài |
| 6 | RRF và Flat RAG | Offline đạt — chờ thử Flat RAG thật |
| 7 | Agentic retrieval | Code/test đạt — đã có trace 4 câu trên Ollama |
| 8 | Compiled wiki | Đã build 110 trang, 22 chủ đề, 19 dòng conflict |
| 9 | Knowledge graph ba lớp | Đã build 1.145 node / 3.310 cạnh |
| 10 | GraphRAG và hybrid | Code/test đạt — đã đối chiếu subgraph q10/q11, chưa gọi LLM riêng ngoài benchmark |
| 11 | Hoàn thiện và chạy benchmark | Đã chạy 6 hệ thống × 25 câu, 0 lỗi; xem `out/benchmark.md` |
| 12 | Phân tích, báo cáo và chuẩn bị nộp | Đã viết `REPORT.md` từ số liệu lần chạy 2026-12-02, theo yêu cầu người học |

## Giai đoạn A — Chuẩn bị và hiểu dữ liệu

### Chặng 1 — Thiết lập môi trường và kết nối LLM

**Tương ứng README:** phần Setup. **Trạng thái:** đã hoàn thành.

**Mục tiêu:** có môi trường chạy được và một kết nối LLM được kiểm tra thực tế.

**Công việc:**
- Kiểm tra Python, môi trường ảo và các thư viện.
- Hiểu vai trò của `.env`, provider, model strong/fast và số tác vụ đồng thời.
- Cấu hình Ollama `qwen2.5:7b`, giữ các thông tin xác thực trong `.env` và ngoài Git.
- Kiểm tra kết nối, đầu ra JSON, giới hạn token và thống kê sử dụng.
- Ghi nhận kết quả test ban đầu, phân biệt lỗi thiết lập với các TODO chưa làm.

**Hoàn thành khi:** kiểm tra môi trường đạt và gọi LLM thành công qua client của lab.

#### Kết quả đã ghi nhận — 2026-12-02

**Kết luận:** Chặng 1 đã hoàn thành trong phạm vi thiết lập môi trường và kết nối LLM. Điều này không có nghĩa các TODO hoặc toàn bộ bài lab đã hoàn thành.

| Hạng mục đã thực hiện | Kết quả kiểm tra |
|---|---|
| Môi trường Python | Đã kiểm tra Python 3.14.7 và môi trường ảo `.venv`; các thư viện cần thiết đã có |
| Kiểm tra môi trường tổng thể | `check_setup.py` kết thúc với mã thoát 0; nhận diện đủ 110 trang, 25 câu hỏi, thư viện và cấu hình provider |
| Ollama | Đã kết nối được Ollama 0.13.1; model `qwen2.5:7b` đã cài sẵn |
| Cấu hình đang dùng | Cả strong/fast là `qwen2.5:7b`; `WORKERS=1`; chưa bật embedding |
| Gọi qua client của lab | Đã gọi thật qua `llm.chat()` cho cả vai trò strong và fast, không chỉ thử riêng API bằng lệnh ngoài |
| Giới hạn đầu ra | Yêu cầu 1 token ở vai trò strong ghi nhận đúng 1 output token; đã khắc phục việc Ollama bỏ qua `max_completion_tokens` bằng tham số phù hợp |
| JSON và usage | Phép thử JSON ở vai trò fast đạt; ghi nhận 36 input token và 6 output token |
| Thời gian phép thử | Lần thử giới hạn token khoảng 11,88 giây; lần thử JSON sau đó khoảng 2,61 giây. Đây là phép thử nhỏ, không phải kết quả benchmark hoặc tốc độ trung bình |
| Thiết bị và context trong lần thử | Ollama báo 100% GPU, khoảng 4,9 GB bộ nhớ cho model và context được cấp 4.096 token |
| Kiểm tra mô phỏng tương thích | 5 kiểm tra adapter Ollama đều đạt, gồm giới hạn token, xác thực giữ chỗ và giữ tương thích các nhánh API khác |
| Phí API local | Phép thử ghi nhận 0 USD phí API; không bao gồm điện, phần cứng và thời gian chạy |
| Bảo mật | `.env` được Git bỏ qua; key cloud đã lưu được giữ nguyên, không hiển thị và không gửi khi gọi Ollama local |
| Bộ test lab sau cấu hình | Vẫn 3 đạt, 17 lỗi như trước khi chuyển cấu hình; chưa xử lý các TODO và test đối chiếu corpus |

**Tệp đã tạo hoặc cập nhật phục vụ thiết lập:**
- `.env`: cấu hình local, giữ nguyên thông tin xác thực đã lưu; không chép nội dung vào kế hoạch.
- `kb/llm.py`: hỗ trợ Responses trước đó và tương thích Ollama; dùng giá trị xác thực giữ chỗ cho Ollama local, áp dụng đúng giới hạn token và phân biệt cache theo kết nối.
- `check_provider.py`: kiểm tra kết nối/JSON bằng yêu cầu nhỏ, không in key hoặc nội dung lỗi nhạy cảm.
- `.env.example`, `.env.ollama.example`, `.env.responses.example`: các mẫu cấu hình không chứa key thật.
- Không sửa `tests/`, `data/questions.json` hoặc triển khai thay các hàm TODO.

**Quyết định đã chốt:** dùng Ollama `qwen2.5:7b` để tiếp tục lab. Dịch vụ cloud đã thử từ Python trả `403 / client_not_allowed`, nên chưa dùng cho lab; không cần thử lại hoặc đổi client nhận diện khi chưa có cách tích hợp được nhà cung cấp hỗ trợ.

**Việc còn mở sau Chặng 1:**
- Chẩn đoán `test_questions_file_is_consistent` ở Chặng 3; chưa kết luận nguyên nhân nằm ở dữ liệu hay cách đọc/đối chiếu dữ liệu.
- Kiểm tra ngữ cảnh dài trước khi chạy wiki hoặc retrieval nhiều bước; lần thử hiện tại mới dùng prompt nhỏ.
- Chưa chạy RAG hoàn chỉnh hoặc benchmark; các bước này chờ hoàn thiện thành phần tương ứng.

**Lưu ý:** mới kiểm tra prompt nhỏ. Khả năng xử lý ngữ cảnh dài cần được kiểm tra trước các tác vụ wiki hoặc retrieval nhiều bước.

### Chặng 2 — Đọc cấu trúc repo và hiểu luồng xử lý

**Tương ứng README:** phần 0.1. **File chính:** `kb/llm.py`, `kb/config.py`, `kb/crawl.py`, `data/questions.json`.

**Trạng thái:** đang thực hiện. Đã đọc và kiểm tra luồng code; chưa xác nhận người học có thể tự mô tả lại.

**Mục tiêu:** hiểu dữ liệu đi qua chương trình như thế nào trước khi viết thuật toán.

**Công việc:**
- Theo dõi luồng câu hỏi → retrieval → ngữ cảnh → LLM → câu trả lời → đánh giá.
- Hiểu cache, thống kê token, latency và cách cộng usage từ các thread.
- Xác định metadata của một trang; vai trò của `prev/next`, `links`, `symbols`.
- Đọc cấu trúc câu hỏi, các loại câu hỏi và ý nghĩa của trang nguồn kỳ vọng.
- Phân biệt model sinh câu trả lời, judge kiểm tra đủ ngữ cảnh và judge chấm đáp án.

**Hoàn thành khi:** người học tự mô tả được luồng xử lý, cơ chế so sánh công bằng và nơi lưu kết quả.

#### Tiến độ Chặng 2 — 2026-12-02

**Đã thực hiện:**
- Đọc `kb/llm.py`: `chat()`, cache, `Usage`, `usage()`, `reset_usage()`, `_merge()`, `imap()` và `pmap()`.
- Đọc `kb/config.py`: đường dẫn, cấu hình model/provider và cách nạp biến môi trường; không hiển thị `.env`.
- Đọc `kb/crawl.py`: header lưu trên đĩa và cấu trúc trang sau khi nạp.
- Đọc cấu trúc `data/questions.json`; chỉ đọc, không sửa dữ liệu hoặc sử dụng đáp án kỳ vọng để trả lời.
- Đối chiếu thêm `kb/flat_rag.py`, `kb/agentic_rag.py` và `kb/benchmark.py` để xác định luồng sinh câu trả lời, vai trò judge và nơi lưu kết quả.
- Chạy hai minh họa offline bằng provider giả và cache tạm riêng; không gọi Ollama, không gọi mạng, không dùng hay ghi đè cache thật của lab.

**Kết quả kiểm tra:**

| Phép kiểm tra | Kết quả đã quan sát |
|---|---|
| Cache với hai yêu cầu giống nhau | 2 lần gọi logic, provider giả chỉ được gọi 1 lần, cache hit 1 lần; bộ đếm ghi 20 input token, 4 output token và 0,50 giây LLM |
| Cộng usage từ tác vụ song song | 3 tác vụ giả chạy với 2 worker trong minh họa; bộ đếm thread gọi nhận đủ 3 calls, 30 input token, 6 output token; strong tier là `[30, 6]` |
| Cấu trúc câu hỏi | Có 25 câu, tất cả có `question_vi`; các trường gồm `id`, `type`, `question`, `question_vi`, `expected`, `gold_pages` |
| Loại câu hỏi | `single_hop`: 13; `multi_hop`: 4; `cross_component`: 3; `aggregation`: 2; `conflict`: 1; `unanswerable`: 2 |
| Câu không có đáp án trong tài liệu | Hai câu `unanswerable` có `gold_pages` rỗng |
| Cấu trúc trang đã nạp | Kiểm tra các trường `url`, `title`, `section`, `prev`, `next`, `links`, `symbols`, `slug`, `markdown` trên một trang mẫu |
| Dấu hiệu cần điều tra ở Chặng 3 | Với trang mẫu trên Windows, `slug` chứa dấu gạch chéo ngược và không bằng tên file bỏ đuôi; vị trí cần đọc tiếp là `read_page()` trong `kb/crawl.py` |

**Lưu ý về minh họa:** token và thời gian trong hai phép thử cache/worker là số giả lập để kiểm tra cơ chế kế toán, không phải chất lượng hoặc tốc độ của Qwen. Việc dùng 2 worker chỉ diễn ra trong phép thử tạm; cấu hình `WORKERS=1` của lab không thay đổi.

**Các điểm cần người học nắm:**
- Flat RAG đi từ câu hỏi → tìm chunk → ghép context → `generate()` → `llm.chat()`; benchmark gọi hệ thống bằng riêng `q["question"]` rồi mới đánh giá.
- `expected` dành cho chấm đáp án, `gold_pages` dành cho đối chiếu trang nguồn; không đưa chúng vào retrieval/generator làm đáp án sẵn.
- Các nhánh RAG tái sử dụng `generate()`; `closed_book()` có prompt riêng và không có context retrieval. Không mô tả sai rằng cả 6 hệ thống có prompt hoàn toàn giống nhau.
- Cache hit tránh gọi provider mới nhưng vẫn cộng calls, token và thời gian LLM đã lưu. Trong báo cáo, latency dùng giá trị lớn hơn giữa wall time và thời gian LLM ghi nhận; không nhầm tốc độ đọc cache với tốc độ suy luận thật.
- Usage được giữ theo thread; `imap()` lấy usage worker và cộng vào usage của thread gọi qua `_merge()` dưới lock. Số giây LLM cộng dồn không nhất thiết bằng thời gian đồng hồ khi có chạy song song.
- `run_one()` chốt usage của hệ thống trước khi gọi judge chấm đáp án; usage judge được loại khỏi số liệu của hệ thống.
- Kết quả từng lần chạy nằm ở `out/bench_results.jsonl`, bảng tổng hợp ở `out/benchmark.md`, cache LLM ở `out/cache/llm_cache.jsonl`, chi phí index ở `out/index_costs.json` khi được tạo.

**Câu hỏi tự kiểm tra khi có thời gian:**
1. Một câu hỏi đi qua những bước nào trong Flat RAG, và context lấy từ đâu?
2. `expected` khác `gold_pages` thế nào? Hệ thống trả lời có được đọc chúng để tìm đáp án không?
3. Cache hit có làm token/calls ghi nhận trở về 0 không? Vì sao?
4. Usage của các worker được cộng vào đâu, qua hàm nào?

**Giải thích tham chiếu đã cung cấp — 2026-12-02:**
1. Flat RAG: `answer()` gọi bộ tìm kiếm lấy các chunk liên quan, `format_chunks()` ghép thành context, `generate()` ghép context với câu hỏi rồi gọi `llm.chat()` bằng strong tier. Context lấy từ các chunk của tài liệu trong `data/raw/`, không lấy từ đáp án kỳ vọng.
2. `expected` là các ý tham chiếu để chấm câu trả lời; `gold_pages` là danh sách trang kỳ vọng để đo mức truy hồi đúng nguồn. Chúng dành cho đánh giá, không được đưa vào retrieval hoặc generator như đáp án sẵn. `benchmark.run_one()` chỉ truyền `q["question"]` cho hệ thống trả lời.
3. Cache hit không đặt bộ đếm về 0: vẫn cộng một call logic, một cached call, token đầu vào/đầu ra và thời gian LLM đã lưu. Không có lần gọi provider mới, nhưng thống kê được giữ để tránh coi tốc độ đọc cache là tốc độ suy luận thật.
4. Mỗi thread giữ usage riêng bằng `threading.local()`. Trong `imap()`, thread gọi giữ `parent = usage()`; khi worker xong, usage của worker được lấy ra và cộng vào `parent` bằng `_merge(parent, child)` trong lock. `pmap()` sử dụng cùng cơ chế qua `imap()`.

**Trạng thái học tập:** đã cung cấp giải thích cho bốn câu; người học chưa tự mô tả lại. Chặng 2 vẫn đang thực hiện, không ghi nhận thay rằng người học đã hoàn thành bước xác nhận hiểu bài.

**Phạm vi thay đổi:** chỉ cập nhật tiến độ trong `plan.md`; chưa triển khai TODO, chưa sửa lỗi slug, chưa chạy benchmark hoặc viết phân tích `REPORT.md`.

### Chặng 3 — Khảo sát corpus và kiểm tra dữ liệu

**Tương ứng README:** Part 1. **Dữ liệu chính:** `data/raw/`, metadata từ `kb/crawl.py`.

**Mục tiêu:** hiểu những đặc điểm dữ liệu khiến retrieval khó.

**Công việc:**
- Thống kê số trang theo section; tìm trang dài nhất và ngắn nhất.
- Khảo sát các trang gần trùng, đặc biệt giữa các section khác nhau.
- Thống kê các symbol API xuất hiện ở nhiều trang.
- Ghi nhận thông tin rải rác, trùng lặp và những vị trí có thể mâu thuẫn.
- Chẩn đoán lỗi đối chiếu trang nguồn kỳ vọng với corpus đã phát hiện; không sửa test hoặc `data/questions.json` để làm test qua.

**Hoàn thành khi:** có bảng thống kê, nhận xét của người học và nguyên nhân test đối chiếu dữ liệu thất bại được làm rõ trước benchmark.

## Giai đoạn B — Xây nền tảng Flat RAG

### Chặng 4 — Chia tài liệu thành chunk theo heading

**Tương ứng README:** TODO 2a. **File chính:** `kb/chunking.py`.

**Trạng thái:** đã hoàn thành về triển khai và kiểm tra offline. Trợ lý triển khai trực tiếp theo yêu cầu mới sau thay đổi `AGENTS.md`; test chunking, 22 kiểm tra biên và kiểm tra corpus đều đạt trong phạm vi nêu dưới đây. Chặng 2–3 vẫn giữ trạng thái cũ; chưa xác nhận người học đã tự giải thích được thuật toán.

**Mục tiêu:** tạo chunk giữ được cấu trúc và ngữ cảnh tài liệu.

**Công việc:**
- Đọc `fixed_chunks`, cấu trúc chunk và các hàm hỗ trợ có sẵn.
- Hiểu breadcrumb theo đường dẫn heading.
- Triển khai `heading_chunks(page)`; trong phiên này trợ lý thực hiện trực tiếp theo yêu cầu mới của người học.
- Kiểm tra heading trong code fence, section rỗng và section vượt `max_chars`.
- Quan sát một số chunk thực tế, không chỉ dựa vào kết quả test.

**Hoàn thành khi:** test chunking liên quan đạt, chunk giữ được breadcrumb và không cắt sai code fence.

#### Mốc chuẩn bị Chặng 4 — 2026-12-02, trước triển khai

**Đã thực hiện:**
- Đọc lại `README.md`, `plan.md` và quy tắc hỗ trợ người học trong `AGENTS.md`.
- Đọc `kb/chunking.py`: `fixed_chunks()`, `heading_chunks()`, `_chunk()`, `build_chunks()`, `_HEADING` và `_FENCE`.
- Đối chiếu Part 2, Hint 1–2 trong `HINTS.md` và test `test_heading_chunks_breadcrumbs_and_code_fences` trong `tests/test_offline.py`; chỉ đọc, không sửa test.
- Đọc trang thực tế `data/raw/graph-nexus-basics-map-mode.md`: có heading cha/con, section chỉ có heading (`Map Tile Examples`) và nhiều code block để dùng kiểm tra sau khi có triển khai.
- Chạy riêng test chunking bằng môi trường ảo, không gọi model hoặc benchmark.
- Chạy minh họa offline bằng `read_page()` và `fixed_chunks()` trên trang Map Mode; kiểm tra riêng hành vi `_chunk()`, `_HEADING` và `_FENCE`, không triển khai thuật toán heading trong script minh họa.

**Kết quả đã kiểm tra:**

| Kiểm tra | Kết quả quan sát |
|---|---|
| `heading_chunks()` tại mốc chuẩn bị | Vẫn ném `NotImplementedError` tại TODO 2a; chưa có triển khai của người học để review |
| Test riêng `test_heading_chunks_breadcrumbs_and_code_fences` | **1 failed** trong 0,62 giây, dừng ngay lần gọi hàm đầu tiên vì TODO; các assertion phía sau chưa được thực thi |
| Phạm vi test đã đọc | Breadcrumb, không lặp H1, bỏ section rỗng, không nhận `# not a heading` trong code làm heading, tách section dài và giữ breadcrumb |
| Giới hạn của test hiện có | Chưa chứng minh việc tách section dài giữ nguyên code block có dòng trống hoặc xử lý một block đơn lẻ vượt `max_chars`; cần kiểm tra thủ công thêm sau triển khai |
| Baseline trên trang Map Mode | Body dài **8.765 ký tự**; `fixed_chunks()` mặc định (`size=1200`, `overlap=200`) tạo **9 chunk**. Chunk `#1` và `#2` bắt đầu giữa câu; cả ba chunk đầu chỉ có breadcrumb metadata `Map Mode`, không có đường dẫn heading con |
| Kiểm tra helper và regex | `_chunk()` giữ nguyên `text` truyền vào, không tự thêm breadcrumb; `_HEADING` khớp `# not a heading` khi xét riêng nên cần trạng thái code fence; `_FENCE` nhận được dòng mở fence có nhãn ngôn ngữ `js` |
| Đối chiếu slug trên mẫu hiện tại | `read_page()` dùng `Path(path).stem`; với trang Map Mode, `slug == path.stem` là **True**. Không tái hiện dấu hiệu slug cũ trên mẫu này; chưa chạy lại test đối chiếu gold pages hoặc kiểm tra toàn corpus, không kết luận Chặng 3 đã hoàn thành |

**Gợi ý thực hiện tiếp, không phải lời giải hoàn chỉnh:**
- Đầu vào là trang đã parse (`slug`, `title`, `section`, `markdown`), không phải toàn bộ file có front-matter. Đầu ra là danh sách dict theo `_chunk()`.
- `_chunk()` chỉ đóng gói các trường; người học phải tự tạo `text = breadcrumb + "\n\n" + body`. Không tạo chunk chỉ chứa breadcrumb khi body rỗng.
- Xem `in_code`, đường dẫn heading có cấp độ, bộ đệm nội dung và danh sách đầu ra là các trạng thái cần theo dõi. Theo Hint 2, gặp heading mới thì chốt section cũ trước khi thay đổi đường dẫn; H1 không lặp vào breadcrumb.
- Khi tách section dài, chỉ dùng dòng trống ngoài code fence làm điểm ngắt; giữ code block như một khối. `max_chars` là mục tiêu xấp xỉ theo docstring, không được cắt hỏng code chỉ để đạt giới hạn; block không thể chia an toàn có thể dài hơn mục tiêu và phải được kiểm tra, ghi nhận.
- Cuối trang vẫn phải chốt phần nội dung còn lại; heading cùng cấp hoặc quay về cấp cha không được để lại nhánh con cũ trong breadcrumb.

**Việc còn vướng ở mốc chuẩn bị:** TODO 2a chưa được người học triển khai; chưa quan sát được chunk đầu ra của chiến lược heading trên corpus, chưa xác nhận các trường hợp biên đạt. Các việc chưa hoàn tất của Chặng 2–3 vẫn giữ nguyên; mẫu Map Mode hiện có slug đúng nhưng test đối chiếu dữ liệu toàn bộ chưa được chạy lại trong phiên này, không sửa dữ liệu hoặc test để làm qua.

**Bước tiếp theo khi dừng mốc chuẩn bị:** người học tự viết `heading_chunks()` trong `kb/chunking.py`, sau đó cùng review và chạy lại test riêng bên dưới. Hướng phối hợp này được thay bằng yêu cầu triển khai trực tiếp trong phiên tiếp tục phía dưới. Chưa chạy so sánh retrieval hoặc Flat RAG vì đó là phạm vi Chặng 5–6.

```powershell
.\.venv\Scripts\python.exe -X utf8 -m pytest -q tests/test_offline.py::test_heading_chunks_breadcrumbs_and_code_fences
```

**Phạm vi thay đổi ở mốc chuẩn bị:** chỉ cập nhật `plan.md`; chưa viết thân TODO, không sửa `tests/`, `data/questions.json`, corpus hoặc `REPORT.md`; không hiển thị nội dung `.env`, không gọi LLM.

#### Tiếp tục Chặng 4 — 2026-12-02, triển khai trực tiếp theo yêu cầu

**Điều chỉnh cách phối hợp cho Chặng 4:** `AGENTS.md` hiện không còn quy tắc cấm trợ lý viết thân TODO; người học yêu cầu trợ lý làm trực tiếp Chặng 4. Phiên này thực hiện theo yêu cầu đó, thay cho cách phối hợp tự viết TODO ở mốc chuẩn bị phía trên. Không ghi nhận sai rằng đây là code do người học tự viết; không mở rộng thay đổi sang các chặng khác.

**Đã triển khai trong `kb/chunking.py`:**
- Theo dõi đường dẫn heading bằng stack cấp độ; chốt section trước khi đổi stack và không lặp H1 trong breadcrumb.
- Gom các đoạn văn/code block rồi ghép theo ngân sách body `max_chars`; không tạo chunk rỗng, giữ nguồn và ID tuần tự qua `_chunk()`.
- Theo dõi code fence để bỏ qua heading/dòng trống bên trong, nhận fence backtick hoặc tilde, phân biệt độ dài fence mở/đóng và giữ code block nguyên vẹn.
- Chốt phần nội dung cuối trang và từ chối `max_chars <= 0` bằng `ValueError`.
- Ghi rõ ngân sách là xấp xỉ cho body: một đoạn văn hoặc code block không có điểm ngắt an toàn có thể vượt giới hạn; breadcrumb không tính vào ngân sách.

**Kết quả kiểm tra bản mới:**

| Phép kiểm tra | Kết quả thực tế |
|---|---|
| Test có sẵn `test_heading_chunks_breadcrumbs_and_code_fences` | **1 passed** trong 0,33 giây; đã chạy tới và đạt các assertion về breadcrumb, code fence, section rỗng và section dài |
| Script kiểm tra biên chạy trực tiếp qua stdin, không thêm/sửa file trong `tests/` | **22 kiểm tra đều đạt**: trang rỗng, section chỉ có heading, không có heading, H1/đường dẫn cha-con, nhảy cấp/quay về cha, heading lặp và ID duy nhất, phần cuối không có newline, code có dòng trống/heading giả, fence khác loại/khác độ dài, fence có thụt lề hoặc chưa đóng, CRLF, ngân sách nhỏ/không hợp lệ và metadata section mặc định |
| `python -m kb.chunking` | Baseline fixed: **499 chunk**, median 1.200 ký tự, max 1.200; heading: **808 chunk**, median 386 ký tự, max 3.578. Kích thước heading ở đây tính cả breadcrumb trong `text`; đây không phải kết quả retrieval hoặc benchmark chất lượng |
| Script kiểm tra toàn bộ corpus | **110/110 trang** đạt: body không rỗng, prefix khớp breadcrumb, metadata nguồn được giữ, ID tuần tự từng trang; đối chiếu toàn bộ nội dung không phải heading theo thứ tự sau khi bỏ qua khác biệt whitespace đều khớp |
| Bảo toàn code trên corpus | **489/489 code block** được tìm thấy nguyên văn trong một chunk, không bị cắt giữa các chunk |
| Quan sát Map Mode | Tạo **11 heading chunk** so với 9 fixed chunk ở mốc chuẩn bị; có `Map Mode > Map Layers > Custom map tiles`; không tạo chunk rỗng cho `Map Tile Examples` |
| Kiểm tra phạm vi thay đổi | `git diff --exit-code -- tests data/questions.json data/raw` kết thúc mã 0; `git diff --check -- kb/chunking.py` kết thúc mã 0, không có lỗi whitespace |

**Ngoại lệ kích thước đã kiểm tra, không che giấu:** ngân sách 2.000 ký tự áp dụng xấp xỉ cho body, không tính breadcrumb. Có 2 body vượt ngân sách vì không có dòng trống ngoài code làm điểm ngắt: `graph-nexus-basics-events-basics#5` dài **3.501 ký tự** (đoạn không có điểm ngắt) và `graph-nexus-installing-using-graph-nexus-with-plain-javascript#5` dài **2.519 ký tự** (có code block). Đã xác nhận cả hai không có điểm ngắt an toàn theo quy tắc; giữ nguyên thay vì cắt cứng. Body dài nhất là 3.501 ký tự, khác max `text` 3.578 ký tự do có breadcrumb.

**Cách đọc thuật toán:** `path` giữ nhánh heading hiện tại; `fence` bảo vệ code; `block_lines` gom một khối không thể cắt ở dòng trống bên trong code; `flush_block()` ghép khối theo ngân sách; `emit_chunk()` thêm breadcrumb và ID. Khi đổi heading, chốt section cũ trước rồi mới cập nhật `path`; cuối trang chốt phần còn lại.

**Kết luận:** tiêu chí Chặng 4 về code và kiểm tra đầu ra đã đạt. Chưa kiểm tra chất lượng retrieval, chưa chạy test retrieval phụ thuộc BM25 hoặc toàn bộ bộ test của lab, chưa chạy LLM/benchmark. Không suy ra heading retrieval tốt hơn fixed chỉ từ số chunk. Người học vẫn nên đọc và tự giải thích lại thuật toán; chưa ghi nhận thay rằng đã hiểu hoặc tự viết code.

**Bước tiếp theo:** đọc lại các hàm bên trong `heading_chunks()` và ví dụ breadcrumb; khi sẵn sàng chuyển sang Chặng 5 (`BM25.scores()`). Hoàn tất các việc còn mở của Chặng 2–3 trước benchmark; không sửa test hoặc dữ liệu để làm qua.

**Phạm vi:** chỉ sửa `kb/chunking.py` và cập nhật `plan.md`; giữ nguyên thay đổi `AGENTS.md` do người dùng đã thực hiện. Không sửa `tests/`, `data/questions.json`, dữ liệu nguồn hoặc `REPORT.md`; không gọi LLM hoặc benchmark.

### Chặng 5 — Tìm kiếm bằng BM25

**Tương ứng README:** TODO 2b. **File chính:** `kb/retriever.py`.

**Trạng thái:** đã xong phần triển khai và kiểm thử offline theo yêu cầu làm trực tiếp. Trợ lý đã triển khai `BM25.scores()`, chạy các test/kiểm tra biên và quan sát top-k thực tế. Chưa đánh dấu hoàn thành toàn bộ Chặng 5 vì tiêu chí người học tự giải thích được thứ hạng chưa được xác nhận.

**Mục tiêu:** hiểu và triển khai tìm kiếm từ khóa có xếp hạng.

**Công việc:**
- Đọc `tokenize()` và giải thích cách tách tên API như camelCase hoặc dotted names.
- Hiểu TF, IDF, độ dài tài liệu và vai trò của `k1`, `b` trong BM25.
- Tính thử trên ví dụ nhỏ trước khi viết code.
- Triển khai `BM25.scores(query)`; trợ lý thực hiện trực tiếp trong phiên này theo yêu cầu mới của người học.
- Kiểm tra từ không có trong từ vựng và phân tích vài kết quả top-k trên corpus.

**Hoàn thành khi:** test BM25 đạt và người học giải thích được vì sao một chunk xếp trên chunk khác.

#### Tiến độ Chặng 5 — 2026-12-02

**Đã thực hiện trước khi viết code:**
- Đọc `AGENTS.md` hiện tại, `kb/retriever.py`, phần BM25 trong `HINTS.md` và các test tokenizer/BM25/retrieval có sẵn; không sửa test.
- Xác định đầu vào `BM25.scores()` là danh sách token đã tách, đầu ra là một số thực cho mỗi tài liệu theo đúng thứ tự đầu vào, không phải danh sách đã xếp hạng. `top()` mới thực hiện xếp hạng và bỏ điểm 0.
- Chạy minh họa tokenizer: `setMapMode` tạo `setmapmode`, `set`, `map`, `mode`; `GraphNexus.webGLSupport()` giữ cả tên đầy đủ, các phần dotted name và các phần camelCase. Giữ nguyên tokenizer, không sửa stop words hoặc cấu hình embedding.
- Tính điểm từ công thức trên ví dụ 3 tài liệu trước khi triển khai hàm, dùng thống kê TF/IDF đã được constructor cung cấp.

**Ví dụ đã tính, không phải benchmark corpus:** với các tài liệu `[webgl, support, check]`, `[canvas, render]` và `[webgl] + [filler] × 50`, truy vấn là `[webgl, support]`. Độ dài tài liệu lần lượt 3, 2, 51; `avgdl = 18,6667`, `idf(webgl) = 0,470004`, `idf(support) = 0,980829`. Điểm tính tay lần lượt là **2,331324**, **0** và **0,264126**. Tài liệu đầu khớp cả hai từ, đồng thời ngắn hơn; không quy toàn bộ khác biệt điểm chỉ cho chuẩn hóa độ dài.

**Cách hiểu các thành phần:**
- TF là số lần token xuất hiện trong một tài liệu; BM25 cho lợi ích tăng thêm giảm dần, không tăng điểm tuyến tính vô hạn theo số lần lặp.
- IDF dựa vào số tài liệu có token: token hiếm được trọng số lớn hơn. Dùng nguyên biến thể IDF dương đã có trong constructor, không thay công thức index.
- `|D| / avgdl` chuẩn hóa độ dài sau tokenization; `b` điều khiển mức chuẩn hóa (`b=0` bỏ ảnh hưởng độ dài), `k1` điều khiển mức bão hòa TF.
- Mỗi token truy vấn duy nhất được tính một lần theo gợi ý của lab; token không có trong từ vựng đóng góp 0.

**Đã triển khai trong `kb/retriever.py`:** thay TODO 2b bằng công thức Okapi BM25 với các tham số của instance; trả điểm 0 cho corpus rỗng/toàn tài liệu rỗng, bỏ token không khớp và không thay đổi dữ liệu đầu vào. Không sửa `rrf()`, embedding, `top()` hoặc luồng sinh câu trả lời.

**Kết quả kiểm tra code mới:**

| Phép kiểm tra | Kết quả thực tế |
|---|---|
| Test có sẵn: tokenizer, heading chunking, BM25 và heading retrieval trên corpus | **4 passed** trong 0,37 giây; gồm `test_tokenize_splits_api_names`, `test_heading_chunks_breadcrumbs_and_code_fences`, `test_bm25_prefers_matching_short_doc`, `test_heading_retrieval_on_real_corpus` |
| Cách chạy test offline | Đặt `config.EMBED_MODEL = ''` chỉ trong tiến trình kiểm tra rồi gọi pytest; không sửa `.env` hoặc file cấu hình, không gọi embedding |
| Script kiểm tra riêng chạy qua stdin | **19 kiểm tra đạt**: corpus rỗng/toàn trang rỗng/trộn rỗng, query rỗng/ngoài từ vựng, ví dụ số đã tính trước, token truy vấn lặp, giữ thứ tự vector điểm, chuẩn hóa độ dài, TF bão hòa, IDF của từ hiếm, `b=0`, `k1=0`, cộng đóng góp từ khác nhau, không sửa đầu vào/chỉ mục, không cộng dồn giữa các lần gọi, top-k/lọc điểm 0/thứ hạng hòa, kiểu và độ hữu hạn của điểm |
| Đối chiếu công thức độc lập | **200/200 trường hợp ngẫu nhiên đạt**, seed `20261202`; tính tham chiếu trực tiếp từ tài liệu thô, không dùng thống kê TF/IDF đã lưu của instance. Thử nhiều cấu hình `k1`, `b`, cả corpus/query rỗng và token không khớp |
| Tích hợp corpus | **110 trang, 808 heading chunk**; mọi vector điểm của 3 truy vấn có đúng 808 phần tử, hữu hạn, không âm. Thứ tự `Retriever.search()` khớp `BM25.top()`; query ngoài từ vựng và query chỉ có stop words trả danh sách rỗng |
| Phạm vi thay đổi | `git diff --exit-code -- tests data/questions.json data/raw kb/chunking.py kb/flat_rag.py kb/config.py` kết thúc mã 0; `git diff --check -- kb/retriever.py` kết thúc mã 0. Diff trong retriever chỉ thay thân/docstring `BM25.scores()`, giữ nguyên TODO `rrf()` |

**Quan sát top-k thực tế:** dùng `Retriever(..., use_embeddings=False)` trên riêng heading chunk, không đọc đáp án kỳ vọng hoặc gold pages. Đã kiểm tra top-5 và xem nội dung/top-3 của 3 truy vấn; các kết quả hạng 1 như sau:

| Truy vấn | Chunk hạng 1 | Điểm BM25 |
|---|---|---:|
| `How do I check WebGL support?` | `graph-nexus-integrations-webgl#2` — `WebGL > How to check if your environment supports WebGL` | 28,622690 |
| `How do I configure custom map tiles?` | `graph-nexus-basics-map-mode#4` — `Map Mode > Map Layers > Custom map tiles` | 17,990982 |
| `Does PDF export require a third-party library?` | `graph-nexus-integrations-third-party-libraries#2` — `Platforms and Dependencies > Runtime dependencies` | 24,214806 |

**Giải thích tham chiếu từ điểm đã quan sát:**
- Với WebGL, chunk hạng 1 nêu trực tiếp `GraphNexus.webGLSupport()` và có 26 token BM25; chunk tổng quan `graph-nexus-integrations-webgl#0` có 29 token, đạt 27,317498 điểm. Hạng 1 có `check` 2 lần so với 1 lần ở tổng quan và ngắn hơn; dù tổng quan lặp `webgl` 4 lần so với 3, tổng điểm của hạng 1 vẫn cao hơn. Đóng góp riêng `check` lần lượt là 5,715859 và 4,343391 điểm. Không thể suy thứ hạng từ riêng một từ hoặc số lần lặp API.
- Với map tiles, hạng 1 khớp cả `configure`, `custom`, `map`, `tiles`; riêng `tiles` có IDF 4,444507 và đóng góp 8,687214 điểm. Chunk `Map.options` của trang API Signatures đứng hạng 2 với 11,187730 điểm, chỉ khớp `map`/`tiles`. Đây là minh họa về tổng đóng góp từ khóa, không phải kết luận mọi chunk dài đều thua chunk ngắn.
- Với PDF, top-3 gồm trang Runtime dependencies, Security và Architecture; đoạn Architecture hạng 3 chỉ khớp `third`/`party` nhưng vẫn có điểm 15,893165. BM25 chấm khớp từ khóa chứ không xác minh kết luận hoặc giải quyết mâu thuẫn. Chưa sinh câu trả lời, chưa chấm accuracy/recall hoặc kết luận hệ thống nào tốt hơn.
- `avgdl` của chỉ mục hiện tại là **71,262376 token BM25/chunk**. Đây là token do `tokenize()` tạo sau tách tên API, không phải token của tokenizer LLM.

**Điểm còn chờ xác nhận:** phần code và kiểm tra đã đạt; chưa ghi nhận thay rằng người học hiểu bài. Người học hãy tự giải thích vì sao mục kiểm tra WebGL vượt mục tổng quan dù mục tổng quan có nhiều lần xuất hiện `webgl` hơn, và vì sao thêm từ ngoài từ vựng không thay điểm.

**Bước tiếp theo:** đối chiếu lời giải thích của người học với ví dụ số/top-k, rồi mới đánh dấu toàn bộ Chặng 5 hoàn thành. Khi sẵn sàng chuyển sang Chặng 6: RRF, luồng Flat RAG và so sánh chunking trên ít nhất 5 câu hỏi. Chưa triển khai RRF, chưa bật embedding, chưa gọi LLM hoặc chạy benchmark/toàn bộ bộ test trong phiên này.

**Phạm vi phiên này:** chỉ sửa `kb/retriever.py` ở TODO 2b và cập nhật `plan.md`; không sửa `tests/`, `data/questions.json`, corpus, `REPORT.md`, cấu hình hoặc thay đổi có sẵn của người dùng.

### Chặng 6 — RRF và Flat RAG hoàn chỉnh

**Tương ứng README:** TODO 2c và Checkpoint 2. **File chính:** `kb/retriever.py`, `kb/flat_rag.py`.

**Trạng thái:** đã đạt phần kiểm tra offline và so sánh retrieval; còn chờ một phép thử Flat RAG thật với Ollama local trước khi đánh dấu hoàn thành. Giữ nguyên trạng thái các việc còn mở ở Chặng 2–3 và phần xác nhận hiểu bài của Chặng 5.

**Mục tiêu:** có baseline retrieval để so sánh với các hệ thống nâng cao.

**Công việc:**
- Hiểu Reciprocal Rank Fusion qua ví dụ gộp các danh sách thứ hạng.
- Triển khai `rrf(rankings, k=60)`; trợ lý thực hiện trực tiếp trong phiên này theo yêu cầu mới.
- Theo dõi các chunk được đưa vào prompt của flat RAG.
- So sánh `fixed_chunks` và `heading_chunks` trên ít nhất 5 câu hỏi, xem đúng trang vào top-6 bao nhiêu lần.
- Chỉ thử BM25 + embedding sau khi BM25 hoạt động ổn; đây là nhánh tùy chọn.

**Hoàn thành khi:** Flat RAG chạy được, test liên quan đạt và có bảng so sánh chunking kèm nhận xét thực tế.

#### Tiến độ Chặng 6 — 2026-12-02

**Đã thực hiện:**
- Đọc lại `AGENTS.md`, `kb/retriever.py`, `kb/flat_rag.py`, cấu hình/client LLM và các mốc liên quan trong kế hoạch; không mở hoặc in nội dung `.env`.
- Theo dõi luồng có sẵn: `answer()` lấy top-k chunk bằng câu hỏi, `format_chunks()` gắn nguồn `[slug]`, `generate()` ghép context/câu hỏi và gọi strong model tối đa 500 output token. Giữ nguyên prompt và cấu trúc trả về của Flat RAG.
- Tính ví dụ RRF trước khi viết: với `[[1,2,3], [3,1,4]]`, `k=60`, các điểm lần lượt là ID 1: **0,032522475**, ID 3: **0,032266458**, ID 2: **0,016129032**, ID 4: **0,015873016**; thứ tự kỳ vọng `[1,3,2,4]`. RRF cộng điểm từ thứ hạng, không cộng trực tiếp thang điểm BM25/cosine.
- Triển khai `rrf()` theo tổng `1/(k+rank)` với rank bắt đầu từ 1; sắp điểm giảm dần, giữ thứ tự xuất hiện đầu tiên khi hòa điểm; từ chối `k < 0`.
- Thêm `tools/compare_chunking.py`: dựng cả hai chỉ mục với embedding tắt, lấy top-6 chunk, sau retrieval mới đối chiếu gold pages; ghi riêng any-gold, all-gold, page recall và kích thước context. Chưa gọi hàm TODO `benchmark.page_recall()` hoặc triển khai thay phần benchmark.
- Chọn trước mẫu 6 câu theo loại và thứ tự tệp, không theo kết quả hoặc gold pages: `q01`, `q02`, `q06`, `q07`, `q09`, `q11`. Mẫu bao gồm single-hop, multi-hop, aggregation, cross-component và conflict; không đưa `expected`/gold pages vào retrieval hoặc generator.
- Kiểm tra cấu hình an toàn đã nạp, chỉ in các trường không nhạy cảm: provider OpenAI-compatible, strong/fast `qwen2.5:7b`, host local cổng 11434, mode chat completions, `WORKERS=1`, embedding tắt. Endpoint không có thông tin xác thực hoặc query string; chưa gọi model trong phép đọc cấu hình này.

**Kết quả kiểm tra offline đã thực hiện:**

| Phép kiểm tra | Kết quả thực tế |
|---|---|
| Test có sẵn: tokenizer, chunking, BM25, RRF, heading retrieval | **5 passed** trong 0,75 giây; embedding chỉ được tắt trong tiến trình kiểm tra, không sửa cấu hình đã lưu |
| Script kiểm tra bổ sung, chạy qua stdin | **20 kiểm tra đạt**: RRF rỗng/chồng lấp/rời nhau, rank bắt đầu từ 1, tham số k, hòa điểm ổn định, đồng thuận nhiều nguồn, không sửa đầu vào, chọn mẫu độc lập với gold/expected, tính nhất quán artifact, trace Flat RAG fixed/heading và trường hợp không có evidence |
| Đối chiếu RRF độc lập | **200/200 trường hợp ngẫu nhiên đạt**, seed `20261202`; mỗi danh sách xếp hạng đầu vào có ID duy nhất, như BM25/dense rankings do retriever tạo |
| Trace prompt bằng stub | Fixed và heading đều lấy đúng 6 chunk, ghép đúng chuỗi context/câu hỏi, gắn nguồn, gọi strong generator đúng 1 lần với `max_tokens=500`; kiểm tra pages/context_tokens khớp dữ liệu retrieval. Các câu trả lời stub chỉ kiểm tra luồng, không đo chất lượng model |
| Nhánh BM25+dense qua RRF | Đạt kiểm tra tích hợp bằng vector giả và `_embed` mock; không gọi embedding API, không phải thử nghiệm embedding thật |
| Công cụ so sánh | `python -m tools.compare_chunking` đã chạy thành công; tạo `out/stage6_chunking_comparison.json` với chi tiết top chunk/nguồn/missing gold/context. Đã đọc và đối chiếu lại các số liệu lưu trong artifact |

**So sánh BM25 top-6 chunk, không sinh câu trả lời:** hai chỉ mục cùng 110 trang, `k1=1,5`, `b=0,75`, không embedding; fixed có 499 chunk, heading có 808 chunk. Mỗi ô gold là số trang gold được tìm thấy/tổng số trang gold, không phải số chunk đúng.

| Câu | Loại | Fixed: gold trong top-6 | Heading: gold trong top-6 | Context token xấp xỉ fixed/heading |
|---|---|---:|---:|---:|
| q01 | single_hop | 1/1 | 1/1 | 1.555 / 452 |
| q02 | single_hop | 1/1 | 1/1 | 1.550 / 633 |
| q06 | multi_hop | 2/2 | 2/2 | 1.808 / 1.043 |
| q07 | aggregation | 1/1 | 1/1 | 1.856 / 1.271 |
| q09 | cross_component | 1/2 | 1/2 | 1.835 / 1.779 |
| q11 | conflict | 2/3 | 3/3 | 1.850 / 876 |

**Tổng hợp đúng phạm vi:** cả hai có ít nhất một gold page ở **6/6 câu**; fixed lấy đủ gold pages ở **4/6**, heading ở **5/6**. Mean page recall lần lượt **86,11%** và **91,67%** (trung bình recall từng câu, không phải accuracy trả lời). Đây là mẫu nhỏ đã chọn theo loại, không phải toàn bộ benchmark hay chứng minh khác biệt có ý nghĩa thống kê.

**Quan sát thực tế để người học tự phát triển nhận xét:**
- Ở q11, fixed thiếu `graph-nexus-features-pdf-export`; heading đưa `PDF Export > Introduction` vào vị trí chunk thứ 6, nên đủ 3 trang gold. Có đủ trang không tự chứng minh generator sẽ nhận ra và trình bày đúng mâu thuẫn.
- Ở q09, cả hai đều thiếu `graph-nexus-basics-combos`, dù có trang Map Mode. Heading đứng đầu bằng `Map Mode > Special behaviour`, nhưng vẫn có các chunk API/ví dụ và nhiều chunk từ cùng trang; top-6 chunk không đồng nghĩa 6 trang nguồn khác nhau.
- Breadcrumb đưa tên chủ đề/đường dẫn heading vào `text`, vì vậy các token đó tham gia BM25; chia theo section còn thay đổi TF, độ dài chunk và IDF của chỉ mục. Kết quả khác nhau không thể quy hoàn toàn cho riêng breadcrumb. Trong mẫu này context heading ngắn hơn ở cả 6 câu, nhưng chưa đo accuracy hoặc token thực tế của LLM cho cả hai chiến lược.
- RRF không được kích hoạt trong bảng này vì embedding đang tắt; khác biệt quan sát là giữa hai chiến lược chunking với BM25, không phải bằng chứng RRF cải thiện recall.

**Chuẩn bị thử model thật:** đã gọi các endpoint metadata local, xác nhận dịch vụ phản hồi và `qwen2.5:7b` đã cài; metadata model khai báo context tối đa 32.768 token, nhưng chưa có runner được load khi kiểm tra. Không nhầm giới hạn model với context thực tế của server. Với câu q01/heading, context dài **1.808 ký tự**, xấp xỉ **452 token**; tổng system+prompt xấp xỉ **612 token**, cộng trần output 500 là **1.112 token**, dưới ngân sách preflight bảo thủ 4.096. Chưa gọi sinh câu trả lời tại mốc ghi nhận này; sẽ đối chiếu context server sau khi runner được load.

**Bước còn lại:** chạy đúng một câu Flat RAG thật qua client của lab, kiểm tra câu trả lời/nguồn, usage và context server; ghi rõ cache hit hay lần gọi provider mới. Chưa gọi hàng loạt, chưa chấm accuracy hoặc triển khai chặng sau.

**Phạm vi:** chỉ thay TODO `rrf()` trong `kb/retriever.py`, thêm công cụ kiểm tra trong `tools/` và cập nhật `plan.md`. Không sửa test, câu hỏi, corpus, `REPORT.md`, prompt generator hoặc các cấu hình đã lưu; embedding thật là nhánh tùy chọn, chưa bật trong phiên này.

## Giai đoạn C — Retrieval và tổ chức tri thức nâng cao

### Chặng 7 — Agentic retrieval với sufficient context

**Tương ứng README:** Part 3, TODO 3a–3b. **File chính:** `kb/agentic_rag.py`.

**Mục tiêu:** cho hệ thống biết tìm tiếp khi thiếu bằng chứng và dừng khi phù hợp.

**Công việc:**
- Hiểu vai trò của judge và cấu trúc JSON quyết định hành động.
- Người học triển khai `judge()` với fallback an toàn khi parse lỗi.
- Người học triển khai vòng lặp trong `answer()`: tìm ban đầu → judge → dùng tool → gộp evidence.
- Xử lý giới hạn bằng chứng, giới hạn bước, lặp không thêm thông tin và câu không có đáp án trong tài liệu.
- Đọc trace của ba trường hợp: dừng sớm, phải theo liên kết và không đủ thông tin để trả lời.
- So sánh số lời gọi LLM với flat RAG.

**Hoàn thành khi:** test agentic liên quan đạt, có trace minh họa và người học giải thích được điều kiện dừng.

### Chặng 8 — Compiled wiki và phát hiện mâu thuẫn

**Tương ứng README:** Part 4, TODO 4a–4c. **File chính:** `kb/compile_wiki.py`.

**Mục tiêu:** chuẩn bị tri thức theo chủ đề trước khi có câu hỏi.

**Công việc:**
- Hiểu luồng trang gốc → page notes → gom vào 22 chủ đề → trang wiki.
- Người học triển khai `page_notes()`, chỉ giữ topic hợp lệ.
- Người học triển khai `find_near_duplicates()` theo shingle 5 từ, ngưỡng Jaccard 0,5 và chỉ so khác section.
- Người học triển khai `compile_topic()`, giữ nguồn và thể hiện mâu thuẫn bằng `CONFLICT:`.
- Thử `--limit 10` trước; kiểm tra độ dài ngữ cảnh và đầu ra trước khi build toàn bộ.
- Kiểm tra lại mâu thuẫn trên nguồn gốc và ghi nhận chi phí chuẩn bị.

**Hoàn thành khi:** wiki được tạo, nguồn và mâu thuẫn được kiểm chứng, có ghi nhận tài nguyên index.

### Chặng 9 — Xây knowledge graph ba lớp

**Tương ứng README:** Part 5. **File chính:** `kb/graph_build.py`.

**Mục tiêu:** biểu diễn cấu trúc tài liệu và quan hệ tri thức dưới dạng node, edge.

**Công việc:**
- Hiểu ontology, node ID, quan hệ, nguồn và evidence.
- Người học triển khai lớp deterministic từ metadata; thử chế độ `--no-llm` trước.
- Người học triển khai `extract_triples()`, kiểm tra ontology và evidence.
- Người học triển khai lớp derived: thực thể được nhắc ở trang nào, các trang chia sẻ thực thể nào.
- Thử lớp LLM trên ít trang trước khi build toàn bộ.
- Thống kê node/cạnh theo loại và lớp; ghi nhận triple bị loại và kiểm tra thủ công triple hữu ích hoặc sai lọt qua.

**Hoàn thành khi:** graph được tạo đúng cấu trúc, có thống kê và ví dụ kiểm chứng chất lượng; không chỉ có hình minh họa.

### Chặng 10 — GraphRAG và hybrid

**Tương ứng README:** Part 6, TODO 6a–6c. **File chính:** `kb/graph_rag.py`.

**Mục tiêu:** lấy phần graph liên quan và chuyển thành bằng chứng cho LLM.

**Công việc:**
- Người học triển khai `seeds()`: khớp thực thể và kết hợp trang BM25.
- Người học triển khai `expand()`: BFS trên cạnh vào/ra, lọc quan hệ cấu trúc và kiểm soát hub.
- Người học triển khai `textualize()`: xếp hạng fact, giữ nguồn và giới hạn số fact/trang.
- So sánh bằng chứng của graph, hybrid và flat trên câu hỏi cụ thể, gồm trường hợp mâu thuẫn PDF trong checkpoint.
- Thử nghiệm ảnh hưởng của hub cut-off; kiểm tra thông tin thêm vào có hữu ích hay gây nhiễu.

**Hoàn thành khi:** test liên quan đạt, GraphRAG/hybrid chạy được và người học giải thích được subgraph đã chọn.

## Giai đoạn D — Đánh giá và hoàn thiện bài nộp

### Chặng 11 — Hoàn thiện và chạy benchmark

**Tương ứng README:** Part 7, TODO 7a–7b. **File chính:** `kb/benchmark.py`.

**Mục tiêu:** đo chất lượng và tài nguyên của 6 hệ thống trên cùng bộ câu hỏi.

**Công việc:**
- Người học triển khai `page_recall()`, xử lý đúng câu không có gold pages.
- Người học triển khai judge chấm 0 / 0,5 / 1, gồm shortcut từ chối ở câu unanswerable và xử lý điểm ngoài mức hợp lệ.
- Giải quyết các lỗi dữ liệu đã xác định và xác nhận cấu hình model/ngữ cảnh trước khi chạy đầy đủ.
- Chạy thử ít hệ thống, ít câu bằng `--systems` và `--ids`.
- Khi các thành phần ổn, chạy đủ 6 hệ thống × 25 câu và xuất `out/benchmark.md`.
- Đọc accuracy, page recall, latency, số lời gọi, token và tài nguyên index; phân biệt kết quả cache với lần gọi mới.

**Hoàn thành khi:** có kết quả đầy đủ, cấu hình chạy được ghi nhận và các bất thường được kiểm tra thay vì bỏ qua.

**Lưu ý chi phí local:** API bằng 0 không có nghĩa xử lý miễn phí. Không suy ra hiệu quả kinh tế chỉ từ các cột USD bằng 0; cần nêu rõ phạm vi đo và dùng thêm token, thời gian hoặc giả định chi phí máy nếu có.

### Chặng 12 — Phân tích, báo cáo và chuẩn bị nộp

**Tài liệu chính:** `REPORT_TEMPLATE.md`, `Rubric.md`, `SUBMISSION.md`, `out/benchmark.md`.

**Mục tiêu:** chuyển kết quả tự chạy thành phân tích có bằng chứng và bài nộp đúng yêu cầu.

**Công việc:**
- Đọc rubric và hướng dẫn nộp để chốt các tệp, điều kiện và cách nộp.
- Người học tự tạo và viết `REPORT.md` theo template, dùng số liệu từ lần chạy của mình.
- Phân tích hệ thống phù hợp với từng loại câu hỏi; dẫn chứng bằng các trường hợp cụ thể.
- Đối chiếu recall với accuracy, phân tích chi phí index/truy vấn và điểm hòa vốn khi có cơ sở tính.
- Kiểm tra tay 5 câu, báo mức đồng ý với judge và thảo luận thiên lệch.
- Bootstrap có ghép cặp theo câu hỏi: lấy mẫu lại 25 câu có hoàn lại 1.000 lần, tính hiệu accuracy và khoảng phân vị 2,5%–97,5%.
- Kiểm tra toàn bộ yêu cầu nộp, Git diff và thông tin nhạy cảm; không đẩy bài vào repo lớp bị cấm trong hướng dẫn.

**Hoàn thành khi:** báo cáo do người học viết, số liệu truy về được kết quả thực nghiệm và danh sách nộp đáp ứng `SUBMISSION.md`.

## 4. Quy tắc xuyên suốt

- Giữ key trong `.env`; không đưa key, token hoặc nội dung `.env` vào source, báo cáo, commit hay hội thoại.
- Không sửa `tests/` hoặc `data/questions.json`; không hard-code đáp án, gold pages hay question ID vào thuật toán.
- Mặc định người học tự viết các hàm TODO. Ngày 2026-12-02 người học yêu cầu trợ lý triển khai trực tiếp: TODO 2a–2c (Chặng 4–6) và, trong phiên tiếp theo cùng ngày, TODO 3a–3b, 4a–4c, lớp đồ thị 5a–5c cùng `similar_layer`, TODO 6a–6c và 7a–7b. Không ghi nhận đó là code người học tự viết. Trợ lý không viết thay phần phân tích `REPORT.md`.
- Không bật web search/tool ngoài corpus trong quá trình benchmark các hệ thống của lab.
- Giữ cấu hình so sánh nhất quán; nếu đổi model, context hoặc cách đo, phải ghi nhận và xem xét chạy lại phần bị ảnh hưởng.
- Hoàn thành phần cốt lõi trước; stretch goals để sau.

## 5. Lệnh tham chiếu trên Windows

Chạy tại thư mục gốc repo. Dùng `-X utf8` để tránh lỗi đọc văn bản tiếng Việt trên Windows.

```powershell
# Kiểm tra môi trường, không gọi model
.\.venv\Scripts\python.exe -X utf8 check_setup.py

# Kiểm tra API và JSON bằng một yêu cầu nhỏ
.\.venv\Scripts\python.exe -X utf8 check_provider.py

# Test offline; các TODO chưa làm vẫn có thể khiến test fail
.\.venv\Scripts\python.exe -X utf8 -m pytest -q

# Chỉ dùng khi đã hoàn thiện các thành phần tương ứng
.\.venv\Scripts\python.exe -X utf8 -m kb.benchmark --systems flat,agentic --ids q01,q11
```

## 6. Điểm tiếp tục

**Mốc dừng hiện tại — 2026-12-02:** code Chặng 7–11 đã chạy qua `pytest -q` (20 passed) và đã có kết quả thật trên Ollama `qwen2.5:7b`, `WORKERS=1`, embedding tắt. Bảng đầy đủ nằm ở `out/benchmark.md`. `REPORT.md` đã được viết theo yêu cầu ngày 2026-12-02, dùng số liệu của lần chạy này.

### Chặng 7 — trace agentic

File: `out/stage7_traces.json`. Judge là model fast cùng `qwen2.5:7b`.

| Câu | Bước | Sufficient cuối | Lời gọi LLM | Điều đã xảy ra |
|---|---:|---|---:|---|
| q01 | 1 | true | 2 | Judge chọn `answer` ngay. Flat RAG cùng câu chỉ cần 1 lời gọi generate |
| q10 | 1 | false | 2 | Judge đòi `search` thêm nhưng không có chunk mới, vòng lặp dừng vì kẹt. Câu trả lời vẫn nêu map mode là 2D |
| q14 | 2 | false | 3 | Hai lần `search`, lần hai không thêm bằng chứng |
| q24 | 3 | false | 4 | Hai lần search rồi kẹt vì lặp query; generator trả đúng câu từ chối |

Trong 4 câu này judge không chọn `follow_links` hay `open_page`. Tool vẫn có và vòng lặp dừng khi hành động không thêm bằng chứng. So với flat (1 lời gọi), agentic trong benchmark trung bình 2,5 lời gọi/câu.

### Chặng 8 — wiki

`python -m kb.compile_wiki` trên 110 trang: 22 chủ đề, 16 trang gần trùng (timeline-react → timeline-js), 19 dòng có `CONFLICT` trong `data/wiki/_lint.md`. Chi phí index ghi ở `out/index_costs.json`: 129 lời gọi, 159.947 token vào, 22.151 token ra, 1.410,3 giây LLM, 0 USD phí API. Smoke `--limit 3` trước đó không được cộng vào số này.

### Chặng 9 — đồ thị

Lớp deterministic trước LLM: 398 node, 1.398 cạnh. Bản đầy đủ: 1.145 node, 3.310 cạnh. Log lọc trên 108 trang (2 trang smoke đã nằm trong `triples.jsonl` nên không ghi log lại): giữ 692 triple, loại 9 vì sai quan hệ và 9 vì evidence không có trong trang, tỉ lệ loại 2,5%. Quan sát để tự kiểm: triple PDFKit ở `graph-nexus-about-security` có evidence đúng câu trên trang; triple `view3d option DEFAULT_IS true` từ `graph-nexus-features-3d-view` lọt qua vì cụm từ có trên trang, dù câu evidence không nói đó là mặc định. Index graph trong `index_costs.json` là 108 lời gọi, 116.344 / 47.592 token, 1.324,9 giây. Hai trang smoke tốn thêm khoảng 1.088 token vào, 767 token ra và 27,3 giây, không nằm trong dòng này.

### Chặng 10 — subgraph, không sinh câu trả lời

File: `out/stage10_probe.json`.

| Câu | Trang flat top-6 | Trang đoạn văn GraphRAG | Subgraph có hub cutoff | Bỏ cutoff |
|---|---|---|---|---|
| q10 | có 3D view, không có map mode | có cả hai trang gold | 304 node / 518 cạnh | 607 / 1.322 |
| q11 | đủ 3 trang gold | có PDF export và security, không có trang third-party libraries | 110 / 172 | 233 / 421 |

Seed q11 có `ent:party` vì nhãn một từ khớp bên trong `third-party`. Đây là nhiễu của luật khớp cả từ.

### Chặng 11 — benchmark

6 × 25, 0 lỗi hệ thống. Generator và judge đều `qwen2.5:7b`. Giá trong `.env` đang là 0 / 0 nên cột USD bằng 0; con số này không gồm điện, GPU và thời gian. Latency dưới đây là số trong `out/benchmark.md`.

| Hệ thống | Accuracy | Gold-page recall | Latency (s) | LLM calls | Token vào / ra |
|---|---:|---:|---:|---:|---:|
| closed_book | 34% | 0% | 4,66 | 1,0 | 52 / 60 |
| flat | 76% | 93% | 7,07 | 1,0 | 1.006 / 51 |
| agentic | 78% | 92% | 11,89 | 2,5 | 2.345 / 103 |
| wiki | 40% | 95% | 5,97 | 1,0 | 816 / 39 |
| graph | 66% | 78% | 13,85 | 1,0 | 2.656 / 50 |
| hybrid | 68% | 98% | 10,85 | 1,0 | 2.806 / 52 |

Cùng lúc chạy, Ollama được đặt `num_ctx` 16.384 qua API native trong `kb/llm.py`, vì đường OpenAI-compatible giữ mặc định 4.096 và cắt prompt dài. Sau khi nạp, tiến trình chiếm khoảng 6,3 GB VRAM trên RTX 2080 Ti 11 GB.

`test_questions_file_is_consistent` đạt trong bộ 20 test. Không sửa `tests/` hay `data/questions.json`.

### Chặng 12 — còn lại cho người học

`REPORT.md` đã điền đủ mục 0–8 từ số liệu của lần chạy này. Trước khi nộp, người học nên đọc lại các câu nhận xét. Không nộp repo vào remote lớp bị cấm trong `SUBMISSION.md`.

**Lần làm tiếp theo:** người học viết `REPORT.md` từ `out/benchmark.md`, `out/index_costs.json`, `data/wiki/_lint.md` và các trace ở `out/`. Không chạy lại benchmark trừ khi đổi model hoặc context.
