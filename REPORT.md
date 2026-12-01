# So sánh sáu phương pháp trả lời câu hỏi trên tài liệu Graph Nexus

**Đinh Phúc Diên · MSSV 2A202603876**  
AI20K K5 · Day 17 · Track 3 — Agent Knowledge Base

## 1. Câu hỏi nghiên cứu và phương pháp

Khi lập trình viên hỏi một SDK dùng hàm nào, một đoạn tài liệu có chữ ký hàm thường đã đủ để trả lời. Nhưng nếu họ hỏi phải cài thư viện nào để xuất PDF, trang hướng dẫn tính năng và trang liệt kê phụ thuộc có thể đưa ra hai câu trả lời khác nhau. Bài nghiên cứu xem xét liệu việc tìm kiếm nhiều bước, biên soạn wiki hoặc xây dựng đồ thị tri thức có cải thiện câu trả lời đủ để bù chi phí so với tra cứu trực tiếp bằng BM25 hay không.

Thí nghiệm sử dụng 110 trang tài liệu của SDK giả lập Graph Nexus. Hai bộ hướng dẫn Timeline chiếm 45 trang và có nhiều đoạn dùng chung. Trên toàn bộ tài liệu, 16 cặp trang thuộc các chuyên mục khác nhau đạt độ tương đồng Jaccard từ 0,5 khi so các cụm năm từ liên tiếp. Hai bản hướng dẫn Accessibility cho JavaScript và React là một ví dụ. Độ dài tài liệu cũng chênh lệch lớn, từ 105 ký tự ở trang ví dụ Team Messages đến 41.246 ký tự ở trang tham chiếu API của Timeline JS.

| Chuyên mục | Trang | Chuyên mục | Trang | Chuyên mục | Trang |
|---|---:|---|---:|---|---:|
| Timeline JS | 24 | Timeline React | 21 | Examples | 13 |
| Features | 12 | Installing | 10 | Basics | 8 |
| Best practices | 7 | Integrations | 6 | About | 5 |
| Graph Nexus | 3 | Site | 1 | **Tổng** | **110** |

Sáu hệ thống trả lời cùng 25 câu hỏi tiếng Anh. *Closed-book* trả lời bằng kiến thức sẵn có của mô hình. *Flat* lấy sáu đoạn có điểm BM25 cao nhất. *Agentic* bắt đầu bằng một lượt tìm, rồi đánh giá liệu có cần đổi từ khóa, mở cả trang hoặc đi theo liên kết. *Wiki* tra cứu trên các bài tổng hợp theo chủ đề. *Graph* tìm thực thể trong câu hỏi, duyệt các quan hệ lân cận rồi chọn dẫn chứng. *Hybrid* bổ sung đoạn từ tài liệu gốc vào kết quả của graph. Đồ thị tận dụng tên API, liên kết và thứ tự trang trong phần siêu dữ liệu. Mỗi trích dẫn được gắn với mã trang nguồn để có thể kiểm tra lại.

Cả sáu hệ dùng GPT-5.4 để sinh câu trả lời. Năm hệ có truy hồi dùng chung lời nhắc yêu cầu dẫn nguồn. GPT-5.4-mini phụ trách ghi chú trang và đánh giá độ đầy đủ của bằng chứng cho agent. Mỗi câu được chấm 0 điểm nếu sai, 0,5 nếu đúng một phần và 1 nếu đúng đầy đủ. Điểm của hệ thống là trung bình trên 25 câu. Chỉ số *recall trang* đo tỷ lệ trang tham chiếu xuất hiện trong ngữ cảnh. Hai câu ngoài phạm vi tài liệu được loại khỏi mẫu tính recall. Token được đếm riêng trên mỗi luồng xử lý rồi cộng về luồng chính. Chi phí dưới đây gồm phần trả lời và truy hồi của từng hệ; phí chấm được tính riêng.

## 2. Kết quả so sánh

| Hệ thống | Điểm trả lời | Recall trang | Giây/câu | Lượt gọi/câu | Token vào/ra mỗi câu | USD/câu | Lỗi |
|---|---:|---:|---:|---:|---:|---:|---:|
| Closed-book | 48% | 0% | 2,52 | 1,0 | 51 / 81 | 0,0013 | 0 |
| Flat | **94%** | 93% | 2,31 | 1,0 | 999 / 91 | **0,0039** | 0 |
| Agentic | **94%** | 92% | 3,41 | 2,1 | 1.582 / 124 | 0,0040 | 0 |
| Wiki | 62% | 98% | 2,02 | 1,0 | 2.174 / 86 | 0,0067 | 0 |
| Graph | 86% | 85% | 2,11 | 1,0 | 2.556 / 83 | 0,0076 | 0 |
| Hybrid | **94%** | 98% | 2,15 | 1,0 | 2.668 / 94 | 0,0081 | 0 |

Việc cấp cho mô hình sáu đoạn tài liệu đã nâng điểm trung bình từ 48% lên 94%. Flat, agentic và hybrid cùng đạt mức cao nhất, nhưng chúng mắc lỗi ở những câu khác nhau. So với flat, hybrid được thêm nửa điểm ở câu mâu thuẫn về PDF (q11) và câu về API bị bỏ khi nâng phiên bản (q13), đồng thời mất nửa điểm ở câu về bố cục mặc định (q03) và thời hạn ngừng hỗ trợ API (q18). Bốn thay đổi này triệt tiêu nhau trên toàn bộ tập câu hỏi. [Kết quả từng câu](out/benchmark.md)

Flat và agentic đạt điểm tối đa trên cả bốn câu nhiều bước. Ở ba câu liên quan đến hai thành phần, hybrid cũng đạt 100%. Trong 13 câu một bước, flat, agentic, graph và hybrid cùng đạt 96%; ở hai câu tổng hợp, flat, agentic và hybrid cùng dẫn đầu với 75%. Cả năm hệ có truy hồi đều từ chối đúng ở hai câu ngoài phạm vi. Lợi thế rõ nhất của wiki và graph xuất hiện ở q11, câu mâu thuẫn duy nhất. Trên nhóm gộp tám câu nhiều bước, liên thành phần và mâu thuẫn, flat và hybrid đạt 93,75%, còn graph đạt 75%. [Kết quả theo loại câu hỏi](out/benchmark.md)

## 3. Bằng chứng nào thực sự đến được mô hình?

**Chọn đoạn theo tiêu đề.** Thử nghiệm dưới đây giữ cố định câu hỏi, BM25 và số đoạn truy hồi. Mỗi ô ghi số trang tham chiếu tìm thấy trong sáu đoạn đầu trên tổng số trang cần cho câu đó.

| Cách chia tài liệu | q01 | q06 | q10 | q11 | q14 | q23 |
|---|---:|---:|---:|---:|---:|---:|
| Cửa sổ cố định, 499 đoạn | 1/1 | 2/2 | 1/2 | 2/3 | 2/2 | 3/3 |
| Theo tiêu đề, 809 đoạn | 1/1 | 2/2 | 1/2 | 3/3 | 2/2 | 3/3 |

Chia theo tiêu đề tìm đủ nguồn ở năm trong sáu câu, nhiều hơn cửa sổ cố định một câu. Tên trang và tên mục đi kèm mỗi đoạn giúp BM25 khớp từ chỉ tính năng ngay cả khi phần thân dùng đại từ hoặc chỉ chứa mã. Điều này đáng kể trong một bộ tài liệu mà riêng `Chart.load` đã xuất hiện ở 12 trang, `Chart.layout` ở 10 trang và `Chart.foreground` ở 8 trang. Bộ tách từ còn giữ cả tên hàm lẫn các thành phần của nó, nên truy vấn có từ “WebGL support” vẫn có thể khớp với `GraphNexus.webGLSupport`.

Ở q11, flat tìm đủ ba trang tham chiếu nhưng chỉ được 0,5 điểm. Đoạn đứng thứ sáu là lời giới thiệu của trang *PDF Export*. Khẳng định bộ ghi PDF đã tích hợp sẵn lại nằm ở mục *Dependencies* ngay sau đó, bên ngoài sáu đoạn. Mô hình nhìn thấy yêu cầu cài PDFKit ở hai nguồn còn lại và trả lời “có”. Một trường hợp tương tự xảy ra ở q21: wiki dẫn đúng trang WebGL nhưng từ chối liệt kê năm ngôn ngữ mà bộ kết xuất không hỗ trợ. Cả hai ví dụ cho thấy recall theo trang có thể đạt 100% ngay cả khi thiếu chính câu văn cần để trả lời. [PDF Export](data/raw/graph-nexus-features-pdf-export.md) · [WebGL](data/raw/graph-nexus-integrations-webgl.md)

**Quyết định tìm thêm của agent.** Agent dừng ngay sau lần đánh giá đầu tiên ở 23/25 câu. Với q01 về cách kiểm tra WebGL, quyết định này hợp lý vì tên hàm đã có trong đoạn đầu. Với q11, cùng quyết định ấy lại khiến agent bỏ qua mâu thuẫn. Với q24 về giá giấy phép, agent tìm thêm hai lần. Lần thứ hai không có bằng chứng mới, và câu trả lời cuối cùng từ chối đưa ra mức giá. Tính trung bình, bước kiểm tra khiến agent dùng thêm 1,08 lượt gọi, 584 token vào và 34 token ra mỗi câu so với flat. Trong 25 câu, agent không tự chọn `follow_links`. Ở phép thử điều hướng riêng từ trang PDF Export, công cụ này trả về ba liên kết (API Index, Cross-Origin Images và Chart Export) cùng trang kế tiếp Right-to-Left Text.

## 4. Wiki và đồ thị xử lý thông tin mâu thuẫn như thế nào?

Wiki gom các tuyên bố về cùng chủ đề trước khi người dùng hỏi. Bài *Export* đặt hai khẳng định cạnh nhau và ghi rõ nguồn của từng vế.

> CONFLICT: Nexus PDF export has no dependencies because the PDF writer is built into Nexus. [graph-nexus-features-pdf-export] vs PDF export uses PDFKit and can also use SVG-to-PDFKit. [graph-nexus-integrations-third-party-libraries]

Đọc hai trang gốc cho thấy cả hai đều nói về thao tác xuất PDF. Wiki nhờ đó được trọn điểm ở q11. Tuy nhiên, trong 37 dòng được đánh dấu còn có cảnh báo ghép yêu cầu của một tính năng tùy chọn với tuyên bố về thư viện lõi. Hai tuyên bố ấy có thể cùng đúng. Giá trị của wiki trong trường hợp này là giúp người đọc tìm được hai đoạn cần đối chiếu. [PDF Export](data/raw/graph-nexus-features-pdf-export.md) · [Platforms and Dependencies](data/raw/graph-nexus-integrations-third-party-libraries.md)

Đồ thị lưu 990 nút và 3.738 cạnh. Phần siêu dữ liệu tạo 266 nút tên API, 110 trang, 11 chuyên mục và 11 đối tượng API. Phần trích xuất bổ sung các nút biểu diễn giá trị (146), tính năng (131), tùy chọn (122), thư viện (51), phương thức (49), thành phần (48), sự kiện (29) và chế độ (16).

| Nguồn tạo cạnh | Số cạnh | Quan hệ và số lần xuất hiện |
|---|---:|---|
| Siêu dữ liệu | 1.242 | MENTIONS 434, LINKS_TO 347, MEMBER_OF 256, IN_SECTION 110, NEXT 95 |
| Mô hình trích xuất | 836 | CONFIGURED_BY 237, PART_OF 194, REQUIRES 159, DEFAULT_IS 124, ALTERNATIVE_TO 53, INCOMPATIBLE_WITH 33, REPLACED_BY 21, IGNORES 15 |
| Suy ra từ hai lớp trên | 1.660 | MENTIONED_IN 1.054, RELATED 606 |

Ba quan hệ minh họa ba nhu cầu thường gặp khi dùng SDK. Chế độ bản đồ cần thư viện Leaflet. Khi nạp dữ liệu, `chart.load` phải đợi `GraphNexus.create` hoàn tất. Khi nâng cấp mã xử lý sự kiện, `chart.on` thay cho `bind`. Dù cả 836 quan hệ trích xuất đều có kiểu hợp lệ và vượt qua kiểm tra dẫn chứng (tỷ lệ loại ở cả hai tiêu chí là 0%), vẫn có lỗi về nghĩa. Cạnh `PDF export → REQUIRES → SVG-to-PDFKit` biến một thư viện *tùy chọn* thành phụ thuộc *bắt buộc*. Ngay trong câu gốc, từ “optionally” xác định sự khác biệt đó. [Security](data/raw/graph-nexus-about-security.md) · [Chart Basics](data/raw/graph-nexus-basics-chart-basics.md) · [Events Basics](data/raw/graph-nexus-basics-events-basics.md)

Ở q11, hai bước duyệt từ các thực thể và ba trang do BM25 chọn đã chạm 51 trang, gồm *PDF Export*, *Security*, *Platforms and Dependencies* và *Upgrading*. Các quan hệ được chọn cùng sáu đoạn văn dẫn về 16 trang và đủ để graph trình bày cả hai vế. Bỏ giới hạn mở rộng qua nút có bậc trên 40 làm đồ thị con tăng từ 202 lên 377 nút, từ 424 lên 1.024 cạnh, và số trang được thăm tăng lên 100. Sau xếp hạng, toàn bộ 9.340 ký tự đưa vào mô hình vẫn giống hệt nhau. Duyệt rộng hơn ở câu này không đổi được câu trả lời.

## 5. Chi phí, độ tin cậy và kết luận

Biên dịch 22 chủ đề wiki cần 132 lượt gọi với 196.754 token vào và 76.248 token ra, ước tính 1,0862 USD. Đồ thị cần 110 lượt gọi với 137.885 token vào và 57.841 token ra, ước tính 1,2123 USD. Ngoài chi phí ban đầu, mỗi câu hỏi dùng wiki đắt hơn flat khoảng 0,00286 USD. Với graph, chênh lệch là 0,00379 USD. Vì chi phí truy vấn cũng cao hơn, cả hai đều không có điểm hòa vốn so với flat ở mức sử dụng đo được. Phép tính dùng đơn giá cấu hình cho một triệu token vào/ra lần lượt là 2,50/15 USD với GPT-5.4 và 0,75/4,50 USD với GPT-5.4-mini. Độ trễ trong bảng tính cả thời gian gọi mô hình được ghi từ lần đầu nếu câu trả lời đến từ bộ nhớ đệm. [Chi phí lập chỉ mục](out/index_costs.json)

GPT-5.4 cũng là mô hình chấm điểm, nên kết quả có thể chịu ảnh hưởng của lối diễn đạt mà chính mô hình ưa dùng. Trong phép chấm ẩn điểm trên năm câu của flat (q03, q09, q13, q17 và q24), người đọc cho mỗi câu 0,8. Khi quy các điểm này về mức gần nhất trên thang chấm của mô hình, hai bên đồng ý ở 4/5 câu. Trường hợp lệch điểm, q13, cho thấy một hạn chế cụ thể của đáp án tham chiếu. Mô hình trừ điểm vì câu trả lời đề cập việc bỏ thao tác `focus` trên nhóm, trong khi tài liệu migration xác nhận chính thay đổi này. [Migration Guide](data/raw/graph-nexus-timeline-js-migration.md)

Với một bộ tài liệu SDK tương tự, em chọn flat làm phương án mặc định. Hệ đạt 94% với chi phí truy vấn chưa bằng một nửa hybrid khi tính theo số liệu trước làm tròn. Chênh lệch điểm quan sát giữa hybrid và flat là 0 điểm phần trăm. Khoảng tin cậy 95% từ bootstrap ghép cặp theo câu hỏi là −8 đến +8 điểm phần trăm (1.000 lần lấy mẫu, seed 17). Kết luận này chỉ áp dụng cho bộ 25 câu và một lần sinh đáp án. Nếu việc tư vấn sai về phụ thuộc phần mềm gây hậu quả lớn, q11 là lý do để thử bước đối chiếu nhiều nguồn trên một tập câu mâu thuẫn rộng hơn trước khi quyết định đầu tư vào wiki hay đồ thị.
