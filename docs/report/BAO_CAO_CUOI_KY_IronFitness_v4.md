BỘ GIÁO DỤC VÀ ĐÀO TẠO
TRƯỜNG ĐẠI HỌC CMC

# BÁO CÁO CUỐI KỲ
## Môn: Phát triển ứng dụng di động

**Tên đề tài:** Ứng dụng tập luyện tại nhà IronFitness (HomeFit)

**Nhóm sinh viên thực hiện:**

| STT | Họ và tên | MSSV |
|---|---|---|
| 1 | Phạm Hoàng Phi | BIT240177 |
| 2 | Giang Văn Quang | BIT240198 |
| 3 | Phạm Văn Huân | BIT240105 |
| 4 | Vũ Quang Anh | BIT240031 |
| 5 | Giang Tuấn Kiệt | BIT240136 |

**Giảng viên hướng dẫn:** Lê Hồng Duy
**Hà Nội, tháng 11/2026**

---

## MỤC LỤC

- Chương 1. Giới thiệu đề tài
- Chương 2. Phân tích và khảo sát hệ thống
- Chương 3. Thiết kế hệ thống
- Chương 4. Phân công nhiệm vụ và quá trình thực hiện
- Chương 5. Xây dựng và triển khai hệ thống
- Chương 6. Kiểm thử và đánh giá hệ thống
- Chương 7. Kết luận và hướng phát triển

---

# CHƯƠNG 1. GIỚI THIỆU ĐỀ TÀI

## 1.1 Bối cảnh và lý do chọn đề tài

Ngồi nhiều, ít vận động là thực trạng phổ biến của sinh viên và nhân viên văn phòng. Phòng tập tốn thời gian di chuyển và chi phí, trong khi nhiều người muốn tập tại nhà nhưng không biết tập bài nào, tư thế ra sao và khó duy trì thói quen. Các ứng dụng hiện có (Home Workout, 30 Day Fitness, Seven…) đáp ứng một phần nhu cầu nhưng bị người dùng phàn nàn về quảng cáo dày đặc, ứng dụng nặng, thu phí nhiều tính năng cơ bản.

Từ thực tế đó, nhóm chọn xây dựng **IronFitness (HomeFit)**: ứng dụng Android hỗ trợ tập luyện tại nhà không cần dụng cụ, có hướng dẫn trực quan, hoạt động được khi mất mạng, kèm máy chủ và trang quản trị web để cập nhật nội dung mà không cần phát hành lại ứng dụng.

## 1.2 Mục tiêu đề tài

**Mục tiêu tổng quát:** xây dựng hệ thống hoàn chỉnh gồm ứng dụng Android, máy chủ REST API và trang quản trị web, vận dụng kiến thức môn Phát triển ứng dụng di động vào một sản phẩm có thể chạy thực tế.

**Mục tiêu cụ thể:**
1. Xây dựng ứng dụng Android (Java, MVVM) với thư viện bài tập theo nhóm cơ, ảnh/GIF minh họa và Workout Player có đếm giờ, nghỉ giữa bài, tạm dừng, bỏ qua.
2. Lưu lịch sử buổi tập theo hướng **offline-first** (Room) và đồng bộ lên máy chủ khi có mạng, không trùng lặp.
3. Xây dựng máy chủ Spring Boot với API REST `/api/v1`, xác thực JWT (access token và refresh token xoay vòng).
4. Xây dựng trang quản trị `/admin` để quản lý nhóm cơ, bài tập, buổi tập, thử thách, người dùng, Premium.
5. Tích hợp quảng cáo AdMob (ID thử nghiệm), ẩn quảng cáo với người dùng Premium.
6. Kiểm thử, đóng gói (Docker) và có phương án triển khai đám mây.

## 1.3 Đối tượng và phạm vi

- **Đối tượng sử dụng:** sinh viên, nhân viên văn phòng, người nội trợ muốn tập tại nhà, nhu cầu tập 10–30 phút mỗi buổi; và quản trị viên nội dung.
- **Nền tảng:** Android (minSdk 26, targetSdk 37), máy chủ chạy trên JVM 17 trở lên, cơ sở dữ liệu MySQL 8.
- **Trong phạm vi:** đăng ký/đăng nhập (Email, Google), hồ sơ và BMI, thư viện bài tập, tập luyện, lịch sử và thống kê, nhắc tập, Thử thách 28 ngày, tự tạo buổi tập, quảng cáo AdMob, trang quản trị.
- **Ngoài phạm vi:** thanh toán thật (In-App Purchase), đăng nhập số điện thoại, lịch tập tự động xếp theo AI, phiên bản iOS.

## 1.4 Công nghệ sử dụng

| Lớp | Công nghệ |
|---|---|
| Android | Java 17, XML + ViewBinding, MVVM, LiveData, Navigation Component, Room, Retrofit + Gson, OkHttp, Glide, AndroidSVG, Google AdMob, Google Sign-In |
| Backend | Spring Boot 4.x, Spring Security + JWT (HS256), Spring Data JPA, Flyway, Thymeleaf + Bootstrap, Bean Validation |
| Cơ sở dữ liệu | MySQL 8 (utf8mb4), Room/SQLite trên thiết bị |
| Công cụ | Git/GitHub (Pull Request), Android Studio, Maven Wrapper, Gradle, Docker, MySQL Workbench |

## 1.5 Bố cục báo cáo

Báo cáo gồm 7 chương: giới thiệu (Chương 1); khảo sát và phân tích yêu cầu (Chương 2); thiết kế kiến trúc, cơ sở dữ liệu, API (Chương 3); phân công và quá trình thực hiện (Chương 4); xây dựng và triển khai (Chương 5); kiểm thử và đánh giá (Chương 6); kết luận và hướng phát triển (Chương 7).

---

# CHƯƠNG 2. PHÂN TÍCH VÀ KHẢO SÁT HỆ THỐNG

## 2.1 Khảo sát nhu cầu người dùng

Nhóm thực hiện khảo sát bằng Google Form (bộ câu hỏi ở `docs/research/questionnaire.md`) và thu **50 phản hồi** (dữ liệu ở `docs/research/responses.csv`). Số liệu thống kê từ tệp này:

| Nội dung | Kết quả nổi bật |
|---|---|
| Độ tuổi | 26–35: 21 · 18–25: 14 · dưới 18: 8 · trên 35: 7 |
| Nghề nghiệp | Văn phòng 24 · Sinh viên 16 · Nội trợ 10 |
| Tần suất tập | Vài lần/tuần 20 · Hiếm khi 13 · Hằng ngày 10 · Không tập 7 |
| Nơi tập | Tại nhà 28 · Công viên 11 · Phòng gym 11 |
| Thời lượng mong muốn | 15–30 phút: 23 · dưới 10 phút: 16 · 30–60 phút: 11 |
| Lý do bỏ app cũ | Quá nhiều quảng cáo 17 · App nặng/lag 11 · Phải trả phí 9 |
| Tính năng quan trọng nhất | Offline 13 · Video/GIF hướng dẫn 13 · Lịch sử tập 11 · Nhắc nhở 7 · Gợi ý theo BMI 6 |
| Thái độ với quảng cáo | Chấp nhận nếu không chen lúc tập 26 · Hoàn toàn đồng ý 12 · Thà trả phí để xóa quảng cáo 12 |
| Sẵn sàng trả phí | 0đ: 23 · dưới 20.000đ: 18 · 20–50k: 9 |

**Nhận xét:** (1) 56% người trả lời tập tại nhà; (2) buổi tập ngắn (dưới 30 phút) chiếm đa số; (3) quảng cáo là nguyên nhân bỏ ứng dụng phổ biến nhất, nhưng phần lớn chấp nhận quảng cáo nếu không làm gián đoạn lúc tập; (4) offline và hướng dẫn trực quan là hai tính năng được ưu tiên hàng đầu; (5) khả năng chi trả thấp nên mô hình "miễn phí có quảng cáo, Premium để ẩn quảng cáo" là hợp lý.

## 2.2 Khảo sát ứng dụng tương tự

Nhóm so sánh các ứng dụng Home Workout, 30 Day Fitness, Seven, Nike Training (chi tiết ở `docs/research/competitors.md`). Điểm chung: kho bài tập lớn, có video; điểm yếu: quảng cáo xuất hiện giữa lúc tập, nhiều tính năng bị khóa sau thanh toán, ứng dụng nặng. IronFitness định vị: **nhẹ, offline-first, quảng cáo không bao giờ xuất hiện khi đang tập, lịch sử miễn phí**.

## 2.3 Chân dung người dùng (Persona)

- **Nam (21 tuổi, sinh viên):** lịch học dày, ít tiền, hay quên tập; cần GIF động tác chuẩn, nhắc tập hằng ngày, quảng cáo không ngắt quãng.
- **Mai (27 tuổi, nhân viên văn phòng):** muốn buổi tập 15–30 phút, theo dõi tiến trình, xem lịch sử, sẵn sàng trả phí nhỏ để xóa quảng cáo.

## 2.4 Yêu cầu chức năng

### 2.4.1 Ứng dụng Android (14 User Story)

| Mã | Chức năng | Mô tả ngắn |
|---|---|---|
| US01 | Tự động đăng nhập | Còn phiên hợp lệ thì vào thẳng màn chính |
| US02 | Đăng ký, đăng nhập | Email và Google |
| US03 | Hồ sơ và BMI | Nhập chiều cao, cân nặng, tính và phân loại BMI |
| US04 | Tập theo nhóm cơ | Bụng, Tay, Ngực, Chân, Toàn thân |
| US05 | Tập theo mục tiêu | Tăng cơ, đốt mỡ, giữ dáng; mức Dễ/Trung bình/Khó |
| US06 | Lọc theo thời lượng | Dưới 7, 7–15, trên 15 phút |
| US07 | Chuẩn bị và xem kỹ thuật | Chi tiết bài, ảnh/GIF, mô tả |
| US08 | Đếm giờ và điều khiển | Tạm dừng, tiếp tục, bỏ qua, quay lại |
| US09 | Nghỉ và tổng kết | Thời gian nghỉ, màn tổng kết buổi tập |
| US10 | Lịch tập | Lịch tháng đánh dấu ngày đã tập |
| US11 | Thống kê | Tổng buổi, tổng phút, calo ước tính, BMI |
| US12 | Offline và đồng bộ | Ghi cục bộ, đồng bộ khi có mạng |
| US13 | Nhắc tập | Thông báo hằng ngày theo giờ chọn |
| US14 | Premium ẩn quảng cáo | Tài khoản Premium không thấy quảng cáo |

Ngoài ra có Thử thách 28 ngày (3 cấp độ) và tự tạo buổi tập (Custom Workout).

### 2.4.2 Trang quản trị web
Đăng nhập quản trị; Dashboard; quản lý nhóm cơ, bài tập (lọc, xóa mềm, nhập/xuất CSV, kiểm tra liên kết media); buổi tập tổng hợp; thử thách 28 ngày; mục Khám phá; cấu hình trang chủ; người dùng và bật/tắt Premium; phát hành nội dung; cấu hình ứng dụng; nhật ký thao tác (audit log).

## 2.5 Yêu cầu phi chức năng

| Nhóm | Yêu cầu |
|---|---|
| Hiệu năng | Mở ứng dụng và vào màn chính dưới 2 giây khi đã đăng nhập; cuộn danh sách mượt (tải khung hình đầu của GIF làm ảnh thu nhỏ) |
| Offline | Xem dữ liệu đã tải và tập luyện khi mất mạng; không crash khi mất mạng |
| Bảo mật | Mật khẩu băm BCrypt; refresh token chỉ lưu dạng băm SHA-256; JWT HS256; phân quyền USER/ADMIN; không đưa bí mật vào Git |
| Toàn vẹn dữ liệu | Đồng bộ buổi tập idempotent theo `(user_id, client_uuid)` |
| Tương thích | Android 8.0 (API 26) trở lên |
| Khả dụng | Giao diện Material, tiếng Việt, hỗ trợ giọng đọc hướng dẫn |
| Bảo trì | Schema quản lý bằng Flyway; tách lớp rõ ràng; tài liệu API/DB làm hợp đồng chung |

## 2.6 Tác nhân và ca sử dụng

- **Người dùng:** đăng ký/đăng nhập, quản lý hồ sơ, chọn và xem bài tập, tập với Player, xem lịch sử và thống kê, đặt nhắc tập.
- **Quản trị viên:** đăng nhập web, quản lý nội dung, quản lý người dùng và Premium.

Sơ đồ Use Case tổng quát xem Hình 3.1 (`docs/report/DIAGRAMS_CHUONG3.md`).

## 2.7 Quyết định phạm vi

- Chọn **AdMob** thay vì In-App Purchase vì không cần tài khoản trả phí, chạy được trên emulator, không phải xác thực biên lai phía server (ADR #8 trong `docs/ADS.md`). Cờ `isPremium` dùng để tắt quảng cáo.
- Media bài tập chỉ lưu **URL** trong cơ sở dữ liệu, máy chủ không lưu tệp.
- Thanh toán, đăng nhập số điện thoại, lịch tập AI nằm ngoài MVP.

---

# CHƯƠNG 3. THIẾT KẾ HỆ THỐNG

## 3.1 Kiến trúc tổng thể

```mermaid
flowchart TD
    subgraph Client["Ứng dụng Android (Java, MVVM, Room)"]
        UI[Fragment / ViewModel]
        REPO[Repository]
        ROOM[(Room + SharedPreferences)]
        UI --> REPO --> ROOM
    end
    subgraph Server["Spring Boot"]
        API["/api/v1 REST + JWT"]
        ADMIN["/admin Thymeleaf + Session"]
        SVC[Service / Repository dùng chung]
        API --> SVC
        ADMIN --> SVC
    end
    DB[(MySQL 8)]
    REPO -- "REST/JSON + JWT" --> API
    SVC -- JDBC --> DB
    AD[Quản trị viên] --> ADMIN
```

Một máy chủ Spring Boot phục vụ cả ứng dụng (REST/JSON, không trạng thái) và trang quản trị (Thymeleaf, phiên HTTP), dùng chung lớp service và repository. Trên Android, luồng dữ liệu: **Fragment → ViewModel → Repository → (Room hoặc Retrofit)**; Room là nguồn dữ liệu cho giao diện.

**Lý do chọn kiến trúc:** MVVM tách giao diện khỏi logic, LiveData an toàn vòng đời; offline-first giúp ứng dụng dùng được khi mất mạng; JWT stateless phù hợp client di động; Flyway giúp thay đổi schema có kiểm soát.

## 3.2 Thiết kế cơ sở dữ liệu máy chủ (MySQL 8)

Bảng mã `utf8mb4`, thời gian lưu UTC, schema do Flyway quản lý (`ddl-auto: none`) qua các tệp `V1`…`V15` trong `backend/src/main/resources/db/migration/`. Năm bảng lõi ở `V1__init.sql`, các bảng còn lại bổ sung ở V6, V7, V14.

```mermaid
erDiagram
    USERS ||--o{ WORKOUT_SESSIONS : "thực hiện"
    USERS ||--o{ REFRESH_TOKENS : "sở hữu"
    CATEGORIES ||--o{ EXERCISES : "chứa"
    CATEGORIES ||--o{ WORKOUT_SESSIONS : "thuộc nhóm"
    WORKOUTS ||--o{ WORKOUT_ITEMS : "gồm"
    EXERCISES ||--o{ WORKOUT_ITEMS : "được dùng"
    CHALLENGE_PROGRAMS ||--o{ CHALLENGE_SESSIONS : "gồm 28 ngày"
    WORKOUTS ||--o{ CHALLENGE_SESSIONS : "là buổi tập của ngày"
```

| STT | Bảng | Ràng buộc chính | Mục đích |
|---|---|---|---|
| 1 | users | UNIQUE email, google_id; role USER/ADMIN; is_premium | Tài khoản, hồ sơ chiều cao/cân nặng (BMI tính khi hiển thị, không lưu) |
| 2 | categories | UNIQUE slug; is_active; updated_at | Nhóm cơ, xóa mềm, hỗ trợ đồng bộ `updatedAfter` |
| 3 | exercises | FK category_id; CHECK đúng một trong `duration_sec` hoặc `reps`; media_type GIF/IMAGE/VIDEO | Bài tập |
| 4 | workout_sessions | UNIQUE (user_id, client_uuid) | Lịch sử buổi tập, chống trùng khi đồng bộ |
| 5 | refresh_tokens | UNIQUE token_hash (SHA-256) | Refresh token đã băm, hạn dùng, thu hồi |
| 6 | workouts | index type, status; cover_image_url | Buổi tập tổng hợp |
| 7 | workout_items | FK workout_id, exercise_id | Động tác trong buổi tập, chia block/vòng |
| 8 | challenge_programs | index (level, version) | Chương trình thử thách Easy/Medium/Hard |
| 9 | challenge_sessions | FK program_id, workout_id | 28 ngày, gồm ngày nghỉ |
| 10 | discover_items | index is_active | Mục tab Khám phá |
| 11 | home_sections | UNIQUE section_key | Cấu hình các khu vực trang chủ |
| 12 | content_releases | UNIQUE version | Lịch sử phát hành phiên bản nội dung |
| 13 | app_configs | UNIQUE config_key | Cấu hình ứng dụng từ xa |
| 14 | audit_logs | index created_at | Nhật ký thao tác quản trị |

## 3.3 Thiết kế cơ sở dữ liệu cục bộ (Room và SharedPreferences)

Room `AppDatabase` (tệp `homefit.db`) gồm các Entity: `CategoryEntity`, `ExerciseEntity`, `WorkoutEntity`, `WorkoutLogEntity` (lịch sử buổi tập; có `userId` để tách tài khoản trên cùng máy, `clientUuid` UNIQUE, cờ `synced`), `UserProfileEntity` (một bản ghi duy nhất, gồm `isPremium`). Mọi thời gian lưu dạng epoch millis UTC.

SharedPreferences: `TokenStore` (access/refresh token, userId), `SyncStore`, `SettingsStore` (nhắc tập), `WorkoutProgressStore` (tiến độ dở dang).

## 3.4 Thiết kế API REST (`/api/v1`)

Định dạng JSON `camelCase`, thời gian ISO-8601 UTC, lỗi trả về theo cấu trúc thống nhất (`ApiError`).

| Nhóm | Endpoint | Mô tả |
|---|---|---|
| Auth | `POST /auth/register`, `/auth/login`, `/auth/google`, `/auth/refresh` | Đăng ký, đăng nhập, đăng nhập Google, làm mới token (xoay vòng) |
| Hồ sơ | `GET /me`, `PUT /me/profile` | Xem và cập nhật hồ sơ |
| Thư viện | `GET /categories?updatedAfter=`, `GET /exercises?categoryId=&updatedAfter=` | Đồng bộ gia tăng |
| Nội dung | `GET /content/sync` | Phiên bản nội dung (`contentVersion`), số bài tập, số buổi tập |
| Lịch sử | `POST /workout-sessions`, `POST /workout-sessions/batch` (tối đa 100), `GET /workout-sessions?from=&to=` | Ghi và đọc buổi tập |

Xác thực: tiêu đề `Authorization: Bearer <accessToken>`; khi 401, `TokenAuthenticator` tự gọi `/auth/refresh`, thất bại thì xóa phiên và về màn đăng nhập.

## 3.5 Thiết kế bảo mật

`SecurityConfig` định nghĩa hai chuỗi lọc: `@Order(1)` cho `/api/**` (stateless, JWT HS256, mở công khai `/api/v1/auth/**`); `@Order(2)` cho `/admin/**` (form login, phiên HTTP, yêu cầu vai trò ADMIN). Mật khẩu băm BCrypt; refresh token lưu băm SHA-256; tài khoản admin đầu tiên tạo khi khởi động từ cấu hình, không nằm trong migration.

## 3.6 Thiết kế các luồng nghiệp vụ chính

**a) Máy trạng thái Workout Player** (`PlayerViewModel`):

```mermaid
stateDiagram-v2
    [*] --> PREPARING: mở buổi tập (5 giây)
    PREPARING --> EXERCISING
    EXERCISING --> RESTING: hết giờ / bấm Hoàn thành
    RESTING --> EXERCISING: hết nghỉ (mặc định 25 giây) hoặc bỏ qua
    EXERCISING --> PAUSED: tạm dừng
    PAUSED --> EXERCISING: tiếp tục
    EXERCISING --> FINISHED: hết bài cuối
    FINISHED --> [*]
```

Bộ đếm dùng `Handler(Looper.getMainLooper())` chạy mỗi 1000 ms, hủy callback ở `onCleared()` để tránh rò rỉ; truy vấn Room chạy trên `AppExecutors.diskIO()` để không gây ANR.

**b) Ghi lịch sử offline-first và đồng bộ:**

```mermaid
sequenceDiagram
    participant U as Người dùng
    participant A as App (Room)
    participant S as Server
    U->>A: Hoàn thành buổi tập
    A->>A: Lưu WorkoutLog (synced=false, clientUuid)
    A->>S: POST /workout-sessions/batch (khi có mạng)
    S->>S: Kiểm tra UNIQUE(user_id, client_uuid)
    S-->>A: Kết quả từng phần tử
    A->>A: Đánh dấu synced=true
```

**c) Đồng bộ nội dung:** quản trị viên sửa nội dung trên web, máy chủ tăng `contentVersion`; khi mở ứng dụng, `ExerciseRepository.refresh()` gọi `/content/sync` và `updatedAfter` để cập nhật Room; nếu mất mạng, ứng dụng dùng dữ liệu cục bộ và dữ liệu dự phòng từ `assets` (`AssetExerciseRepository`).

**d) Quảng cáo:** banner ở cuối màn Danh mục, Danh sách bài, Lịch sử/Thống kê; interstitial sau khi hoàn thành buổi tập (tối đa 1 lần mỗi 3 phút theo quy tắc thiết kế); **không có quảng cáo khi Player đang chạy**; Premium không thấy quảng cáo.

## 3.7 Thiết kế giao diện

Ứng dụng dùng Single-Activity với Navigation Component (`nav_graph.xml`), thanh điều hướng 4 tab: **Tập luyện, Khám phá, Báo cáo, Cài đặt**, cùng luồng Splash → Đăng nhập/Đăng ký, Chi tiết bài tập, Workout Player, Tổng kết. Quy chuẩn màu, chữ ở `docs/design/tokens.md`. Phong cách Material, ảnh minh họa 2D nền trắng.

---

# CHƯƠNG 4. PHÂN CÔNG NHIỆM VỤ VÀ QUÁ TRÌNH THỰC HIỆN

## 4.1 Tổ chức nhóm và vai trò

| TV | Họ và tên | MSSV | Vai trò | Phạm vi chính |
|---|---|---|---|---|
| TV1 | Phạm Hoàng Phi | BIT240177 | Tech Lead / PM | Duyệt mã, hợp đồng API/DB, phần dùng chung; phụ trách Backend ở tuần cuối |
| TV2 | Vũ Quang Anh | BIT240031 | Android A | `ui/auth`, `ui/profile`, `ui/history`, nhắc tập, `data/prefs` |
| TV3 | Giang Văn Quang | BIT240198 | Android B | `ui/library`, `ui/player`, `data/local` (bài tập) |
| TV4 | Giang Tuấn Kiệt | BIT240136 | Backend và Admin Web | `backend/` |
| TV5 | Phạm Văn Huân | BIT240105 | UI/UX, QA, Content | `docs/design`, dữ liệu mẫu, khảo sát thị trường, kiểm thử |

Phần giao diện (TV6 trong kế hoạch) do cả nhóm cùng làm. Vai trò lấy từ `docs/TASKS_WEEK1.md`–`TASKS_WEEK4.md`.

## 4.2 Phân công theo nghiệp vụ xuyên suốt (Backend ↔ Room ↔ UI)

Để mỗi thành viên nắm được luồng dữ liệu đầu cuối và bảo vệ được phần của mình, nhóm còn chia 5 nhiệm vụ theo nghiệp vụ (`Phan_Chia.md`).

| STT | Nghiệp vụ | Trọng tâm kỹ thuật | Người phụ trách |
|---|---|---|---|
| 1 | Xác thực JWT, phân quyền Premium, đồng bộ hồ sơ hai chiều | `AuthRepository`, `TokenStore`, `ApiClient`, `AdsManager` | [điền tên – Thành viên 1] |
| 2 | Đồng bộ nội dung (`contentVersion`) và cache offline | `ExerciseRepository`, `AppDatabase`, Admin Web | [điền tên – Thành viên 2] |
| 3 | Điều khiển tập luyện (Player), đa luồng, tối ưu UI | `PlayerViewModel`, `ActiveWorkoutHolder`, `Handler`, `TextToSpeech` | [điền tên – Thành viên 3] |
| 4 | Thử thách 28 ngày và Custom Workout Builder | `ChallengeRepository`, `CustomWorkoutRepository` | [điền tên – Thành viên 4] |
| 5 | Thống kê, tính calo, nhắc tập hệ thống | `ReportFragment`, `ReminderReceiver`, `BootReceiver` | [điền tên – Thành viên 5] |

Mỗi thành viên khi trình bày trả lời 3 câu: dữ liệu đi từ đâu (API hay Room); xử lý ở lớp nào, chạy trên luồng nào; mất mạng hoặc dữ liệu rỗng thì xử lý ra sao.

## 4.3 Quy trình làm việc

- **Chốt hợp đồng trước khi viết mã:** `docs/API.md` và `docs/DATABASE.md` là nguồn sự thật; mã mâu thuẫn tài liệu thì sửa tài liệu cùng Pull Request.
- Mỗi người làm trên nhánh riêng, mở Pull Request vào `main`; Tech Lead duyệt theo danh sách kiểm tra (đúng phạm vi, khớp API/DB, build được, không lộ bí mật, đã cập nhật tài liệu) rồi Squash and merge.
- Thông điệp commit dạng `loại(phạm vi): mô tả [mã việc]`, ví dụ `feat(auth): API đăng ký [W1-TV4-03]`.
- Thay đổi CSDL chỉ bằng tệp Flyway mới `V{n}__mo_ta.sql`, không sửa tệp đã chạy.
- Mỗi tính năng Android dùng tệp chuỗi riêng (`strings_auth.xml`, `strings_library.xml`…) để tránh xung đột.
- Tiêu chí hoàn thành: build thành công, đúng luồng chính, không lỗi khi xoay màn hình, mất mạng hoặc dữ liệu rỗng, tài liệu đã cập nhật.

## 4.4 Tiến độ theo 4 tuần

| Tuần | Mục tiêu | Kết quả chính |
|---|---|---|
| 1 | Setup và nền tảng | Tạo repo, khung Android và Backend, chốt `API.md`/`DATABASE.md`, đăng ký/đăng nhập đầu-cuối, danh mục và bài tập mẫu vào Room, khảo sát thị trường |
| 2 | Chức năng cốt lõi | Thư viện bài tập, Workout Player, lịch sử offline và đồng bộ, hồ sơ BMI, Admin Web, tích hợp AdMob (`docs/ADS.md`) |
| 3 | Mở rộng và hoàn thiện | Thử thách 28 ngày, tự tạo buổi tập, Khám phá, nhắc tập, bổ sung dữ liệu 95 bài tập, đồng bộ nội dung, tích hợp tính năng |
| 4 | Ổn định, kiểm thử, báo cáo | Đóng băng tính năng, phân loại và sửa lỗi, kiểm thử, báo cáo, slide, tập dượt demo, gắn tag `v1.0.0` |

> Ghi chú: nhóm cần đối chiếu ngày cụ thể với lịch sử `git log` khi nộp. Các tuần 2 và 3 tóm tắt từ `TASKS_WEEK2.md`, `TASKS_WEEK3.md`.

## 4.5 Khó khăn gặp phải và cách xử lý

| Khó khăn | Cách xử lý |
|---|---|
| Android phụ thuộc Backend ở đầu dự án | Chốt hợp đồng API sớm; dữ liệu dự phòng từ `assets`; ưu tiên Backend trước |
| Xung đột khi nhiều người sửa cùng tệp | Nhánh riêng, phạm vi thư mục riêng, tệp chuỗi riêng, Squash and merge |
| Ảnh minh họa không đồng nhất, tải chậm | Chuyển sang ảnh 2D phẳng nền trắng; `MediaLoader` tải khung hình đầu cho danh sách, `loadFull` cho chi tiết; `fitCenter` |
| Máy chủ miễn phí ngủ đông, request đầu chậm | Màn Splash chờ, thiết lập timeout (kết nối 15 s, đọc 25 s) và thử lại |
| Dữ liệu seed ghi đè URL media đã chỉnh | `DataSeeder` bỏ qua nếu CSDL đã có bài tập |
| Lỗi ép kiểu dữ liệu trong Navigation | Chuẩn hóa tham số truyền qua Navigation (Safe Args) |

---

# CHƯƠNG 5. XÂY DỰNG VÀ TRIỂN KHAI HỆ THỐNG

## 5.1 Môi trường phát triển và quy mô mã nguồn

JDK 17 trở lên, Spring Boot 4.x (Maven Wrapper), MySQL 8, Android Studio, Gradle.

| Thành phần | Quy mô (theo thống kê mã nguồn hiện có) |
|---|---|
| Android (`android/`) | 130 tệp Java (~11.300 dòng), 45 layout XML, minSdk 26, targetSdk 37, versionName 1.1 |
| Backend (`backend/`) | ~95 tệp Java (~5.700 dòng), 17 endpoint REST, 12 controller quản trị, 20 template Thymeleaf, 14 tệp migration Flyway, 14 bảng |
| Kiểm thử | 60 `@Test` Backend (9 lớp), 12 `@Test` Android (3 lớp) |

## 5.2 Xây dựng ứng dụng Android

**5.2.1 Mạng và xác thực.** `ApiClient` khởi tạo Retrofit + Gson + OkHttp; `AuthInterceptor` gắn Bearer token, `TokenAuthenticator` tự làm mới token khi gặp 401. Luồng: `SplashFragment` (kiểm tra phiên) → `LoginFragment` (Email và Google Sign-In gửi ID Token tới `/auth/google`) → `RegisterFragment`; `AuthValidator` kiểm tra đầu vào.

**5.2.2 Trang chủ, Thử thách 28 ngày, tự tạo buổi tập.** `HomeWorkoutFragment` hiển thị chuỗi ngày tập (`StreakCalculator`), tiến độ thử thách, chip nhóm cơ và danh sách bài theo mục tiêu. Lộ trình 4 tuần ở `ChallengeWeekFragment`/`ChallengeDayFragment` (tiến độ lưu qua `ChallengeRepository`); `CustomWorkoutFragment` cho phép chọn bài từ thư viện, thiết lập số hiệp/lần/thời gian, rồi chuyển thành danh sách buổi tập đưa vào Player qua `ActiveWorkoutHolder`.

**5.2.3 Thư viện bài tập và Workout Player.** `CategoryFragment`, `ExerciseListFragment`, `ExerciseDetailFragment` đọc từ Room, đồng bộ phần thay đổi qua `ExerciseRepository.refresh()`. `MediaLoader` dùng Glide (và AndroidSVG cho ảnh vector). `PlayerViewModel` xử lý đủ chu trình PREPARING (5 s) → EXERCISING → RESTING (25 s, cộng thêm giây hoặc bỏ qua) → PAUSED → FINISHED, giọng đọc `TextToSpeech`, lưu tiến độ dở dang qua `WorkoutProgressStore`. Khi kết thúc, hiển thị interstitial rồi chuyển tới `WorkoutSummaryFragment` để lưu vào Room và kích hoạt đồng bộ.

**5.2.4 Lịch sử, báo cáo, hồ sơ.** `HistoryFragment` dựng lịch tháng lưới 42 ô, không phụ thuộc thư viện ngoài. `ReportFragment` tổng hợp số buổi, số phút, calo ước tính, cân nặng, chiều cao, BMI (`BmiCalculator`). `ProfileFragment` cập nhật hồ sơ lên `PUT /me/profile` theo hướng ghi Room trước, đồng bộ sau.

**5.2.5 Nhắc tập, AdMob, Premium.** `SettingsFragment` chọn giờ bằng `MaterialTimePicker`; từ Android 13 xin quyền `POST_NOTIFICATIONS`; `ReminderScheduler` dùng `AlarmManager`, `ReminderReceiver` phát thông báo, `BootReceiver` khôi phục lịch sau khi khởi động lại máy. `AdsManager` dùng ID thử nghiệm của Google và gọi `setAdsEnabled(false)` khi `isPremium = true`.

## 5.3 Xây dựng Backend và trang quản trị

**5.3.1 Bảo mật và nạp dữ liệu.** Hai chuỗi lọc như mục 3.5. `AdminInitializer` tạo quản trị viên mặc định từ cấu hình; `DataSeeder` và `AssetExerciseImporter` nạp nhóm cơ, bài tập, buổi tập và thử thách khi CSDL chưa có dữ liệu.

**5.3.2 Nghiệp vụ REST.** `AuthService`: đăng ký, đăng nhập (BCrypt), đăng nhập Google (`GoogleIdTokenVerifier`), xoay vòng refresh token. `WorkoutSessionService` xử lý đồng bộ lô tối đa 100 buổi, mỗi buổi một giao dịch (`TransactionTemplate`) để một phần tử lỗi không hỏng cả lô, bắt `DataIntegrityViolationException` để idempotent theo `(userId, clientUuid)`.

**5.3.3 Trang quản trị.** 12 controller, 20 template Thymeleaf + Bootstrap: Dashboard (tổng người dùng, Premium, bài tập, buổi tập), Danh mục, Bài tập (lọc, xóa mềm, nhập/xuất CSV, kiểm tra media bằng HTTP HEAD), Buổi tập, Thử thách, Khám phá, Trang chủ, Người dùng (bật/tắt Premium), Phát hành nội dung, Cấu hình, Nhật ký.

*(Chèn ảnh chụp màn hình tại đây: Hình 5.1 Splash/Đăng nhập; 5.2 Trang chủ và Thử thách; 5.3 Chi tiết bài, Player, Tổng kết; 5.4 Lịch sử, Báo cáo, Hồ sơ; 5.5 Nhắc tập và Premium; 5.6 Dashboard admin; 5.7 Quản lý bài tập admin.)*

## 5.4 Đóng gói và triển khai

**Chạy cục bộ:** tạo CSDL `homefit` (utf8mb4), chạy `./mvnw.cmd spring-boot:run` trong `backend/`; Android dùng `api_base_url` trong `api_config.xml` (trên emulator là `http://10.0.2.2:<cổng>/api/v1/`), bản debug cho phép HTTP qua `network_security_config.xml`.

**Docker:** `backend/Dockerfile` multi-stage (JDK build, JRE chạy), profile `prod` đọc `DB_URL`, `DB_USERNAME`, `DB_PASSWORD`, `JWT_SECRET`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `PORT` từ biến môi trường.

**Đám mây:** theo `docs/DEPLOY.md`, phương án chính là Backend trên **Render** (Docker, free tier 512 MB, cấu hình `-Xmx256m`) với MySQL trên **Aiven**; phương án dự phòng **Railway**. Trong mã có đường dẫn nạp ảnh từ `https://ironfitness-et3g.onrender.com`.

---

# CHƯƠNG 6. KIỂM THỬ VÀ ĐÁNH GIÁ HỆ THỐNG

## 6.1 Phương pháp

Ba nhóm: (1) kiểm thử tự động Backend (đơn vị/validation và tích hợp HTTP + CSDL); (2) kiểm thử đơn vị Android cho logic thuần Java; (3) kiểm thử chức năng thủ công và đo hiệu năng API bằng `scripts/perf-api.ps1`.

## 6.2 Kiểm thử tự động Backend

| STT | Lớp kiểm thử | Loại | Số `@Test` | Cần MySQL | Kết quả |
|---|---|---|---|---|---|
| 1 | CategoryFormValidationTest | Đơn vị | 5 | Không | Đạt 5/5 |
| 2 | ExerciseFormValidationTest | Đơn vị | 6 | Không | Đạt 6/6 |
| 3 | WorkoutSessionRequestValidationTest | Đơn vị | 6 | Không | Đạt 6/6 |
| 4 | TokenServiceTest | Đơn vị (JWT) | 4 | Không | Đạt 4/4 |
| 5 | WorkoutSessionRulesTest | Đơn vị (nghiệp vụ) | 4 | Không | Đạt 4/4 |
| 6 | AuthApiIntegrationTest | Tích hợp | 11 | Có | *[điền sau khi chạy `mvnw verify`]* |
| 7 | LibraryAndSessionsIntegrationTest | Tích hợp | 16 | Có | *[điền]* |
| 8 | AdminWebIntegrationTest | Tích hợp | 7 | Có | *[điền]* |
| 9 | ServerApplicationTests | Context | 1 | Có | *[điền]* |

25/25 ca đơn vị đạt (khớp với `backend/target/surefire-reports`: 0 lỗi, 0 thất bại). 35 ca tích hợp cần MySQL đang chạy nên chưa có kết quả xác minh trong báo cáo này.

## 6.3 Kiểm thử đơn vị Android

| Lớp | Nội dung | Số `@Test` | Kết quả |
|---|---|---|---|
| BmiCalculatorTest | 4 ngưỡng BMI, giá trị biên 18.5/25.0/30.0, miền hợp lệ (50–250 cm, 20–300 kg) | 9 | Đạt |
| DateUtilsTest | Phân tích ISO-8601 có/không hậu tố Z, chuỗi rỗng/sai; mốc đầu/cuối tháng | 2 | Đạt |
| ExampleUnitTest | Mẫu mặc định | 1 | Đạt |

Chạy bằng `./gradlew testDebugUnitTest`: 12/12 đạt.

## 6.4 Kiểm thử chức năng thủ công

| Mã | Chức năng | Các bước | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|---|---|
| TC01 | Tự động đăng nhập | Đóng, mở lại app khi đã đăng nhập | Vào thẳng màn chính dưới 2 giây; token hết hạn không refresh được thì về đăng nhập | *[Đạt/Không đạt]* |
| TC02 | Đăng ký/Đăng nhập | Sai email, mật khẩu ngắn, sai mật khẩu, mất mạng, đúng | Báo lỗi đúng chỗ; thành công vào màn chính | *[ ]* |
| TC03 | Hồ sơ và BMI | Nhập 4 ngưỡng, bỏ trống một trường | Hiển thị đúng chỉ số; trống thì ẩn thẻ BMI, không lỗi | *[ ]* |
| TC04 | Chọn bài và lọc | Chip nhóm cơ, mục tiêu, thời lượng | Danh sách đúng; mở được chi tiết | *[ ]* |
| TC05 | Workout Player | Bài đếm giây và bài theo reps; Pause/Resume/Next/Previous; xoay màn hình | Đủ các trạng thái; không mất tiến trình | *[ ]* |
| TC06 | Offline và đồng bộ | Tắt mạng tập 1 buổi; bật mạng, mở Lịch sử | Lưu `synced=false`, hiện trên lịch; đồng bộ không trùng | *[ ]* |
| TC07 | Nhắc tập | Android 13+: từ chối/cho phép quyền, chọn giờ, khởi động lại máy | Từ chối thì tắt công tắc; cho phép thì thông báo đúng giờ, giữ lịch sau reboot | *[ ]* |
| TC08 | AdMob và Premium | Tài khoản thường và Premium; mất mạng | Thường thấy banner/interstitial thử nghiệm; Premium không thấy; không crash | *[ ]* |
| TC09 | Quản trị web | Đăng nhập admin; thêm/sửa/ẩn bài tập; nhập CSV; bật/tắt Premium | Lưu vào MySQL, ghi audit log, cập nhật sang app | *[ ]* |

## 6.5 Kiểm thử hiệu năng API

Chạy `powershell -ExecutionPolicy Bypass -File scripts\perf-api.ps1 -BaseUrl http://localhost:8090 -Runs 30 -Concurrency 10` (backend phải đang chạy). Kết quả chỉ mang tính tham khảo trên máy phát triển.

| Kịch bản | Số lần | TB (ms) | Min | P95 | Max |
|---|---|---|---|---|---|
| P03a Đăng nhập | | | | | |
| P03b `GET /categories` | | | | | |
| P03c `GET /exercises` | | | | | |
| P03d Ghi 1 buổi tập | | | | | |
| P04 Đồng bộ lô 100 buổi | | | | | |
| P05 Song song `GET /exercises` | thành công ___/___ · thông lượng ___ req/s | | | | |

*(Cần điền số liệu thực tế sau khi chạy script.)*

## 6.6 Đánh giá

**Mức hoàn thiện chức năng:** hệ thống đã hiện thực đầy đủ các luồng cốt lõi: xác thực, hồ sơ và BMI, thư viện bài tập theo nhóm cơ/mục tiêu/thời lượng, Thử thách 28 ngày, tự tạo buổi tập, Workout Player dạng máy trạng thái, lịch sử offline với đồng bộ idempotent, nhắc tập, quảng cáo AdMob theo trạng thái Premium và trang quản trị nhiều phân hệ.

**So với yêu cầu khảo sát:** đáp ứng ba nhu cầu hàng đầu (offline, hướng dẫn bằng ảnh/GIF, lịch sử); quảng cáo không xuất hiện khi đang tập.

**Hạn chế và lỗi đã biết** (rà soát mã nguồn):
1. **Bảo mật cấu hình:** `application.properties` đang chứa mật khẩu MySQL và tài khoản admin mặc định; cần chuyển sang tệp cục bộ không đưa vào Git hoặc biến môi trường. Cấu hình hiện bỏ qua CSRF cho `/admin/**`.
2. **Thống kê:** `ReportFragment` ước tính calo bằng `phút × 6` và gán cứng chuỗi ngày là "0/1", dù `StreakCalculator` đã có và dùng ở trang chủ; có chỗ truy cập `userProfile.heightCm` chưa kiểm tra null.
3. **Lệch client–server:** app gọi `GET /me/stats` nhưng máy chủ chưa có endpoint này; cổng mặc định backend là 8090 trong khi `api_config.xml` trỏ 8080; còn hộp thoại gỡ lỗi trong `LoginFragment`.
4. Đăng nhập Google đã có mã nhưng cần cấu hình client ID để dùng thật; Premium hiện mô phỏng (chưa có thanh toán).
5. Chưa có kết quả kiểm thử tích hợp (cần MySQL), kiểm thử thủ công và đo hiệu năng.

---

# CHƯƠNG 7. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 7.1 Kết quả đạt được

- Hoàn thành hệ thống ba thành phần: ứng dụng Android (Java, MVVM, Room, Retrofit), máy chủ Spring Boot (REST + JWT + Flyway + MySQL) và trang quản trị Thymeleaf.
- Thư viện bài tập với ảnh minh họa 2D, Workout Player có giọng đọc, Thử thách 28 ngày, tự tạo buổi tập, lịch sử và thống kê, nhắc tập khởi động lại vẫn giữ, quảng cáo AdMob với Premium ẩn quảng cáo.
- Cơ chế offline-first và đồng bộ idempotent (`clientUuid`), đồng bộ nội dung theo `contentVersion`.
- Quy trình làm việc nhóm bằng Git/Pull Request, tài liệu hợp đồng API/DB, 72 `@Test` tự động (25 Backend đơn vị và 12 Android đã chạy đạt).
- Đóng gói Docker và có phương án triển khai Render + Aiven.

## 7.2 Bài học kinh nghiệm

- Chốt hợp đồng API/DB sớm giúp Android và Backend làm song song ít xung đột.
- Offline-first làm phức tạp đồng bộ nhưng cải thiện rõ trải nghiệm; idempotency là then chốt.
- Phải tách bí mật khỏi mã nguồn ngay từ đầu; kiểm thử tích hợp cần môi trường CSDL ổn định.
- Phân chia theo nghiệp vụ đầu-cuối giúp mỗi thành viên hiểu toàn hệ thống.

## 7.3 Hạn chế

Xem mục 6.6: cấu hình bảo mật, thống kê calo/chuỗi ngày chưa chính xác, lệch cổng và endpoint `/me/stats`, thiếu số liệu kiểm thử tích hợp và hiệu năng, Premium chưa có thanh toán thật.

## 7.4 Hướng phát triển

**Ngắn hạn (sửa hạn chế):**
- Đưa bí mật ra biến môi trường, bật CSRF cho `/admin`, thống nhất cổng, bổ sung hoặc bỏ `/me/stats`, gỡ hộp thoại debug.
- Dùng `StreakCalculator` cho Báo cáo; tính calo theo công thức MET:
  $$\text{Calo (kcal)}=\frac{\text{MET}\times 3.5\times \text{cân nặng (kg)}\times (\text{giây tập}/60)}{200}$$
  chỉ cộng thời gian tập thực tế (loại thời gian chuẩn bị và nghỉ), với hệ số MET theo cường độ (HIIT/cardio ≈ 8.5, thân trên ≈ 6.5, chân mông ≈ 5.5, bụng/core ≈ 4.0, giãn cơ ≈ 2.5).
- Chạy và ghi nhận đầy đủ kiểm thử tích hợp, thủ công, hiệu năng; bổ sung kiểm thử UI (Espresso).

**Dài hạn:**
- Thanh toán thật (Google Play Billing) cho Premium; ID AdMob thật.
- Gợi ý bài tập cá nhân hóa theo BMI, lịch sử, mục tiêu; tích hợp Health Connect/Google Fit.
- Video hướng dẫn qua ExoPlayer/CDN, đa ngôn ngữ, chế độ tối, widget và thống kê nâng cao (biểu đồ cân nặng).
- Triển khai ổn định lên đám mây có CI/CD, giám sát; phiên bản iOS.

---

## TÀI LIỆU THAM KHẢO

1. Tài liệu Android Developers: Room, Navigation, ViewModel/LiveData, WorkManager/AlarmManager. https://developer.android.com
2. Spring Boot, Spring Security, Spring Data JPA Reference. https://docs.spring.io
3. Flyway Documentation. https://documentation.red-gate.com/flyway
4. Google AdMob for Android. https://developers.google.com/admob/android
5. Tài liệu nội bộ dự án: `docs/API.md`, `docs/DATABASE.md`, `docs/ADS.md`, `docs/DEPLOY.md`, `docs/research/*`, `docs/TASKS_WEEK1–4.md`.
