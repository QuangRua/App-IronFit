# Mã Mermaid cho các hình Chương 3 (đánh số khớp báo cáo v3.1)

Dán từng khối vào https://mermaid.live để xuất PNG/SVG rồi chèn vào Word.
Hình 3.1, 3.3, 3.4, 3.5, 3.7 vẽ mới; các hình còn lại rút gọn từ `USER_STORIES.md`.

## Hình 3.1: Use Case tổng quát
```mermaid
flowchart LR
    U([Người dùng])
    A([Quản trị viên])
    subgraph APP["Ứng dụng Android HomeFit"]
        UC1(Đăng ký / Đăng nhập Email, Google)
        UC2(Xem và cập nhật hồ sơ, BMI)
        UC3(Chọn bài tập theo nhóm cơ / mục tiêu / thời lượng)
        UC4(Xem chi tiết bài tập)
        UC5(Tập với Workout Player)
        UC6(Xem lịch sử và thống kê)
        UC7(Đặt nhắc tập)
        UC8(Đồng bộ dữ liệu)
    end
    subgraph WEB["Trang quản trị web"]
        UC9(Đăng nhập và xem Dashboard)
        UC10(Quản lý bài tập và nhóm cơ)
        UC11(Bật / tắt Premium)
        UC12(Nhập bài tập từ CSV)
    end
    U --- UC1 & UC2 & UC3 & UC4 & UC5 & UC6 & UC7
    UC5 -. include .-> UC8
    A --- UC9 & UC10 & UC11 & UC12
```

## Hình 3.2: Tổng quan Epic và User Story
```mermaid
mindmap
  root((IronFitness App))
    Epic 1: Xác thực và Tài khoản
      US01: Tự động đăng nhập
      US02: Đăng ký, đăng nhập Email/Google
      US03: Hồ sơ và BMI
    Epic 2: Kế hoạch và Khám phá
      US04: Tập theo nhóm cơ
      US05: Tập theo mục tiêu
      US06: Lọc theo thời lượng
    Epic 3: Thực hiện buổi tập
      US07: Chuẩn bị và kỹ thuật
      US08: Đếm giờ và điều khiển
      US09: Nghỉ và tổng kết
    Epic 4: Lịch sử và Đồng bộ
      US10: Lịch tập
      US11: Thống kê
      US12: Offline và Cloud Sync
    Epic 5: Cài đặt và Trải nghiệm
      US13: Nhắc tập
      US14: Premium ẩn Ads
```

## Hình 3.3: Kiến trúc tổng thể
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

## Hình 3.4: ERD
```mermaid
erDiagram
    USERS ||--o{ WORKOUT_SESSIONS : "thực hiện"
    USERS ||--o{ REFRESH_TOKENS : "sở hữu"
    CATEGORIES ||--o{ EXERCISES : "chứa"
    CATEGORIES ||--o{ WORKOUT_SESSIONS : "thuộc nhóm"
    USERS {
        bigint id PK
        string email UK
        string password_hash
        string google_id
        string display_name
        string role "USER | ADMIN"
        boolean is_premium
        decimal height_cm
        decimal weight_kg
        datetime created_at
        datetime updated_at
    }
    CATEGORIES {
        bigint id PK
        string name
        string slug UK
        string icon_url
        int sort_order
        boolean is_active
        datetime updated_at
    }
    EXERCISES {
        bigint id PK
        bigint category_id FK
        string name
        text description
        string media_url
        string media_type "GIF | VIDEO"
        int duration_sec
        int reps
        int rest_sec
        int sort_order
        boolean is_active
        datetime updated_at
    }
    WORKOUT_SESSIONS {
        bigint id PK
        bigint user_id FK
        bigint category_id FK
        string client_uuid "UNIQUE cùng user_id"
        datetime started_at
        datetime completed_at
        int total_seconds
        int exercises_done
    }
    REFRESH_TOKENS {
        bigint id PK
        bigint user_id FK
        string token_hash "SHA-256"
        datetime expires_at
        boolean revoked
        datetime created_at
    }
```

## Hình 3.5: MVVM + Repository
```mermaid
flowchart LR
    V["View<br/>Activity / Fragment"] -- thao tác --> VM["ViewModel<br/>LiveData"]
    VM -- quan sát --> V
    VM --> R["Repository"]
    R -- "đọc/ghi (nguồn chính)" --> L[("Room")]
    R -- "đồng bộ khi có mạng" --> N["Retrofit + OkHttp<br/>AuthInterceptor, TokenAuthenticator"]
    N --> S[("Spring Boot API")]
    N -- "ghi kết quả vào" --> L
```

## Hình 3.6: Điều hướng và cấu trúc gói
```mermaid
flowchart TD
    M[MainActivity + NavHostFragment] --> T1[Tập luyện: HomeWorkoutFragment]
    M --> T2[Khám phá: DiscoverFragment]
    M --> T3[Lịch sử: HistoryFragment]
    M --> T4[Cài đặt: SettingsFragment]
    S[SplashFragment] --> LG[LoginFragment] --> RG[RegisterFragment]
    S --> T1
    LG --> T1
    T1 --> EL[ExerciseListFragment] --> ED[ExerciseDetailFragment]
    EL --> PL[PlayerFragment] --> WS[WorkoutSummaryFragment]
    T2 --> FG[FilteredGroupsFragment] --> EL
    T4 --> PF[ProfileFragment]
```

## Hình 3.7: Máy trạng thái Workout Player
```mermaid
stateDiagram-v2
    [*] --> IDLE
    IDLE --> PREPARING: loadExercises
    PREPARING --> EXERCISING: hết 5 giây
    EXERCISING --> RESTING: hết giờ / bấm Xong / Next (còn bài)
    RESTING --> EXERCISING: hết nghỉ (rest_sec, mặc định 15s)
    EXERCISING --> FINISHED: xong bài cuối
    EXERCISING --> PAUSED: Pause
    RESTING --> PAUSED: Pause
    PREPARING --> PAUSED: Pause
    PAUSED --> EXERCISING: Resume
    EXERCISING --> EXERCISING: Previous
    FINISHED --> [*]: lưu Room và đồng bộ
```

## Hình 3.8: Tuần tự đồng bộ offline-first
```mermaid
sequenceDiagram
    autonumber
    actor U as Người tập
    participant P as PlayerViewModel
    participant R as Room
    participant S as SyncRepository
    participant API as Server
    U->>P: Hoàn thành buổi tập
    P->>R: Lưu log (clientUuid mới, synced=false)
    P->>S: syncPending()
    alt Mất mạng / chưa đăng nhập
        S-->>R: Giữ synced=false (thử lại lần mở app sau)
    else Có mạng và đã đăng nhập
        S->>API: POST /workout-sessions/batch
        alt 200 OK
            API-->>S: Danh sách clientUuid đã xử lý hoặc đã tồn tại
            S->>R: markSynced(uuids)
        else Lỗi mạng / server
            S-->>R: Giữ synced=false
        end
    end
```

## Hình 3.9: Khởi động và xác thực
```mermaid
flowchart TD
    A[Mở ứng dụng] --> B[SplashFragment]
    B --> C{Token hợp lệ?}
    C -- Có --> D[HomeWorkoutFragment]
    C -- "Không / hết hạn" --> E[LoginFragment]
    E --> F{Phương thức}
    F -- Email --> G{AuthValidator hợp lệ?}
    G -- Không --> H[Báo lỗi tại ô nhập]
    G -- Có --> I["POST /auth/login"]
    F -- Google --> J[Lấy ID Token] --> K["POST /auth/google"]
    I --> L{Kết quả}
    K --> L
    L -- Thành công --> M[Lưu token vào TokenStore + restoreHistory] --> D
    L -- Thất bại --> N[Snackbar báo lỗi]
    E -- Chưa có tài khoản --> R[RegisterFragment] --> D
```

## Hình 3.10: Tính BMI
```mermaid
flowchart LR
    A[Nhập chiều cao cm] --> C["BMI = kg / (m x m)"]
    B[Nhập cân nặng kg] --> C
    C --> D{Phân loại}
    D -- "< 18,5" --> E[Gầy - vàng]
    D -- "18,5 - 24,9" --> F[Bình thường - xanh lá]
    D -- "25,0 - 29,9" --> G[Thừa cân - cam]
    D -- ">= 30" --> H[Béo phì - đỏ]
    E & F & G & H --> I[Cập nhật thẻ BMI]
    I --> J[Lưu thay đổi] --> K["Room + PUT /me/profile"]
    X[Thiếu chiều cao/cân nặng] --> Y[Ẩn thẻ BMI]
```

## Hình 3.11: Chọn bài tập
```mermaid
flowchart TD
    A[HomeWorkoutFragment] --> B{Cách chọn}
    B -- Chip nhóm cơ --> C[Lọc theo GroupKey]
    B -- "Mục tiêu (PopularWorkoutGenerator)" --> D{Cấp độ}
    D -- Dễ --> D1["11-15 phút, 2 vòng"]
    D -- "Trung bình" --> D2["20-22 phút, 3 vòng"]
    D -- Khó --> D3["25-28 phút, cường độ cao"]
    B -- "Khám phá: lọc thời lượng" --> E["< 7 / 7-15 / > 15 phút"] --> F[FilteredGroupsFragment]
    C --> G[ExerciseListFragment]
    D1 & D2 & D3 --> G
    F --> G
    G --> H[Bắt đầu tập: PlayerFragment]
```

## Hình 3.12: Lịch sử và thống kê
```mermaid
flowchart TD
    A[Tab Lịch sử] --> B[HistoryViewModel truy vấn Room]
    B --> C[Lịch tháng 42 ô, chấm ngày có tập]
    B --> D["SUM(totalSeconds), COUNT(*)"] --> E[Tổng số buổi và tổng số phút]
    C -- Chọn một ngày --> F[Danh sách buổi tập trong ngày]
```

## Hình 3.13: Nhắc tập
```mermaid
flowchart TD
    A[Bật công tắc nhắc nhở] --> B{Android 13+ và chưa có quyền?}
    B -- Có --> C[Xin POST_NOTIFICATIONS]
    C -- Từ chối --> D[Tắt công tắc, báo từ chối]
    C -- Cho phép --> E[MaterialTimePicker]
    B -- Không --> E
    E --> F[Lưu SettingsStore] --> G[ReminderScheduler đặt AlarmManager]
    G --> H[Đến giờ: ReminderReceiver hiện thông báo]
    R[Khởi động lại máy] --> BR[BootReceiver BOOT_COMPLETED] --> I[Đọc SettingsStore, đặt lại báo thức]
```

## Hình 3.14: Premium và quảng cáo
```mermaid
flowchart LR
    A[ProfileViewModel theo dõi UserProfileEntity] --> B{isPremium?}
    B -- true --> C["AdsManager.setAdsEnabled(false)"] --> D[Ẩn adContainer, không tải ads]
    B -- false --> E["AdsManager.setAdsEnabled(true)"] --> F[Tải Banner AdMob]
```

## Hình 3.15: Xử lý ngoại lệ
```mermaid
flowchart TD
    E1["Access Token hết hạn (401)"] --> R1["TokenAuthenticator làm mới token; thất bại thì về LoginFragment"]
    E2["Mất mạng khi đăng ký/đăng nhập"] --> R2["Snackbar báo lỗi, giữ nguyên form"]
    E3["Mất mạng khi lưu buổi tập"] --> R3["Lưu Room (synced=false), tự đồng bộ khi có mạng"]
    E4["Thiếu chiều cao/cân nặng"] --> R4["Ẩn thẻ BMI, không lỗi"]
```

