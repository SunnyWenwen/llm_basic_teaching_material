## 多輪對話流程圖


```mermaid
flowchart TD
    H[(歷史對話上下文 / Conversation State)] -.-> P[Prompt Construction]
    U[使用者新輸入] --> P

    P -->|call LLM API| R[assistant response]

    R --> O[本輪輸出（UI顯示）]
    R -.-> H
```

---

## 範例情境：3 輪對話（對應流程圖節點）

---

### 第 1 輪

#### H：歷史對話上下文
```json
[]
```

#### U：使用者新輸入
我明天要去台北出差，天氣如何？

#### P：Prompt Construction
```json
[
  { "role": "user", "content": "我明天要去台北出差，天氣如何？" }
]
```

#### P → R：call LLM API
（將上述 messages 傳入 LLM）

#### R：assistant response
明天台北可能多雲，有短暫陣雨，建議攜帶雨具。

#### O：本輪輸出
明天台北可能多雲，有短暫陣雨，建議攜帶雨具。

#### R -.-> H（更新後）
```json
[
  { "role": "user", "content": "我明天要去台北出差，天氣如何？" },
  { "role": "assistant", "content": "明天台北可能多雲，有短暫陣雨，建議攜帶雨具。" }
]
```

---

### 第 2 輪

#### H：歷史對話上下文
```json
[
  { "role": "user", "content": "我明天要去台北出差，天氣如何？" },
  { "role": "assistant", "content": "明天台北可能多雲，有短暫陣雨，建議攜帶雨具。" }
]
```

#### U：使用者新輸入
那氣溫大概多少？

#### P：Prompt Construction
```json
[
  { "role": "user", "content": "我明天要去台北出差，天氣如何？" },
  { "role": "assistant", "content": "明天台北可能多雲，有短暫陣雨，建議攜帶雨具。" },
  { "role": "user", "content": "那氣溫大概多少？" }
]
```

#### P → R：call LLM API

#### R：assistant response
明天台北氣溫約在 22 到 28 度之間。

#### O：本輪輸出
明天台北氣溫約在 22 到 28 度之間。

#### R -.-> H（更新後）
```json
[
  { "role": "user", "content": "我明天要去台北出差，天氣如何？" },
  { "role": "assistant", "content": "明天台北可能多雲，有短暫陣雨，建議攜帶雨具。" },
  { "role": "user", "content": "那氣溫大概多少？" },
  { "role": "assistant", "content": "明天台北氣溫約在 22 到 28 度之間。" }
]
```

---

### 第 3 輪

#### H：歷史對話上下文
```json
[
  { "role": "user", "content": "我明天要去台北出差，天氣如何？" },
  { "role": "assistant", "content": "明天台北可能多雲，有短暫陣雨，建議攜帶雨具。" },
  { "role": "user", "content": "那氣溫大概多少？" },
  { "role": "assistant", "content": "明天台北氣溫約在 22 到 28 度之間。" }
]
```

#### U：使用者新輸入
需要帶外套嗎？

#### P：Prompt Construction
```json
[
  { "role": "user", "content": "我明天要去台北出差，天氣如何？" },
  { "role": "assistant", "content": "明天台北可能多雲，有短暫陣雨，建議攜帶雨具。" },
  { "role": "user", "content": "那氣溫大概多少？" },
  { "role": "assistant", "content": "明天台北氣溫約在 22 到 28 度之間。" },
  { "role": "user", "content": "需要帶外套嗎？" }
]
```

#### P → R：call LLM API

#### R：assistant response
建議攜帶薄外套，早晚可能稍涼，加上下雨時體感溫度會下降。

#### O：本輪輸出
建議攜帶薄外套，早晚可能稍涼，加上下雨時體感溫度會下降。

#### R -.-> H（更新後）
```json
[
  { "role": "user", "content": "我明天要去台北出差，天氣如何？" },
  { "role": "assistant", "content": "明天台北可能多雲，有短暫陣雨，建議攜帶雨具。" },
  { "role": "user", "content": "那氣溫大概多少？" },
  { "role": "assistant", "content": "明天台北氣溫約在 22 到 28 度之間。" },
  { "role": "user", "content": "需要帶外套嗎？" },
  { "role": "assistant", "content": "建議攜帶薄外套，早晚可能稍涼，加上下雨時體感溫度會下降。" }
]
```

