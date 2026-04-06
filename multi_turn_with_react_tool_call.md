## ReAct / Tool Calling 範例（含多輪）

```mermaid
flowchart TD
    H[(歷史對話上下文 / Conversation State)] -.-> P[Prompt Construction]
    U[使用者新輸入] --> P

    P -->|call LLM API| D{LLM output type}

    D -->|tool call| T[執行 Tool]
    T --> TR[tool result]
    TR -.-> H
    TR --> P

    D -->|final response| R[assistant response]

    R --> O[本輪輸出（UI顯示）]
    R -.-> H
```

---

## 範例情境：查詢天氣（多輪）

---

# 第 1 輪

## H：歷史對話上下文
```json
[]
```

## U：使用者新輸入
台北明天會下雨嗎？

---

## 第一次 call LLM（產生 tool call）

### P：Prompt Construction
```json
[
  { "role": "user", "content": "台北明天會下雨嗎？" }
]
```

### call LLM API → D：tool call
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "name": "get_weather",
      "arguments": {
        "location": "台北",
        "date": "明天"
      }
    }
  ]
}
```

---

## Tool 執行

### T：執行 Tool
呼叫 weather API

### TR：tool result
```json
{
  "forecast": "多雲短暫陣雨",
  "rain_probability": 70
}
```

### 寫回 H（tool call + tool result）
```json
[
  { "role": "user", "content": "台北明天會下雨嗎？" },
  {
    "role": "assistant",
    "tool_calls": [
      {
        "name": "get_weather",
        "arguments": {
          "location": "台北",
          "date": "明天"
        }
      }
    ]
  },
  {
    "role": "tool",
    "name": "get_weather",
    "content": {
      "forecast": "多雲短暫陣雨",
      "rain_probability": 70
    }
  }
]
```

---

## 第二次 call LLM（產生最終回覆）

### P：Prompt Construction
```json
[
  { "role": "user", "content": "台北明天會下雨嗎？" },
  {
    "role": "assistant",
    "tool_calls": [
      {
        "name": "get_weather",
        "arguments": {
          "location": "台北",
          "date": "明天"
        }
      }
    ]
  },
  {
    "role": "tool",
    "name": "get_weather",
    "content": {
      "forecast": "多雲短暫陣雨",
      "rain_probability": 70
    }
  }
]
```

### call LLM API → D：final response

### R：assistant response
明天台北有較高機率下雨（約 70%），建議攜帶雨具。

### O：本輪輸出（UI顯示）
明天台北有較高機率下雨（約 70%），建議攜帶雨具。

### R -.-> H（更新後）
```json
[
  { "role": "user", "content": "台北明天會下雨嗎？" },
  {
    "role": "assistant",
    "tool_calls": [
      {
        "name": "get_weather",
        "arguments": {
          "location": "台北",
          "date": "明天"
        }
      }
    ]
  },
  {
    "role": "tool",
    "name": "get_weather",
    "content": {
      "forecast": "多雲短暫陣雨",
      "rain_probability": 70
    }
  },
  {
    "role": "assistant",
    "content": "明天台北有較高機率下雨（約 70%），建議攜帶雨具。"
  }
]
```

---

# 第 2 輪（需要兩次 tool call）

## H：歷史對話上下文
```json
[
  { "role": "user", "content": "台北明天會下雨嗎？" },
  {
    "role": "assistant",
    "tool_calls": [
      {
        "name": "get_weather",
        "arguments": {
          "location": "台北",
          "date": "明天"
        }
      }
    ]
  },
  {
    "role": "tool",
    "name": "get_weather",
    "content": {
      "forecast": "多雲短暫陣雨",
      "rain_probability": 70
    }
  },
  {
    "role": "assistant",
    "content": "明天台北有較高機率下雨（約 70%），建議攜帶雨具。"
  }
]
```

## U：使用者新輸入
那我明天適合騎腳踏車通勤嗎？

---

## 第一次 call LLM（產生第 1 次 tool call）

### P：Prompt Construction
```json
[
  { "role": "user", "content": "台北明天會下雨嗎？" },
  {
    "role": "assistant",
    "tool_calls": [
      {
        "name": "get_weather",
        "arguments": {
          "location": "台北",
          "date": "明天"
        }
      }
    ]
  },
  {
    "role": "tool",
    "name": "get_weather",
    "content": {
      "forecast": "多雲短暫陣雨",
      "rain_probability": 70
    }
  },
  {
    "role": "assistant",
    "content": "明天台北有較高機率下雨（約 70%），建議攜帶雨具。"
  },
  { "role": "user", "content": "那我明天適合騎腳踏車通勤嗎？" }
]
```

### call LLM API → D：tool call
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "name": "get_temperature",
      "arguments": {
        "location": "台北",
        "date": "明天"
      }
    }
  ]
}
```

---

## Tool 執行（第 1 次）

### T：執行 Tool
呼叫 temperature API

### TR：tool result
```json
{
  "temperature_range": "22-28°C"
}
```

### 寫回 H（第 1 次 tool call + tool result）
```json
[
  ...,
  {
    "role": "assistant",
    "tool_calls": [
      {
        "name": "get_temperature",
        "arguments": {
          "location": "台北",
          "date": "明天"
        }
      }
    ]
  },
  {
    "role": "tool",
    "name": "get_temperature",
    "content": {
      "temperature_range": "22-28°C"
    }
  }
]
```

---

## 第二次 call LLM（產生第 2 次 tool call）

### P：Prompt Construction
```json
[
  ...完整 history（含 get_temperature 的 tool result）
]
```

### call LLM API → D：tool call
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "name": "get_wind",
      "arguments": {
        "location": "台北",
        "date": "明天"
      }
    }
  ]
}
```

---

## Tool 執行（第 2 次）

### T：執行 Tool
呼叫 wind API

### TR：tool result
```json
{
  "wind_speed": "28 km/h",
  "wind_level": "偏強"
}
```

### 寫回 H（第 2 次 tool call + tool result）
```json
[
  ...,
  {
    "role": "assistant",
    "tool_calls": [
      {
        "name": "get_wind",
        "arguments": {
          "location": "台北",
          "date": "明天"
        }
      }
    ]
  },
  {
    "role": "tool",
    "name": "get_wind",
    "content": {
      "wind_speed": "28 km/h",
      "wind_level": "偏強"
    }
  }
]
```

---

## 第三次 call LLM（產生最終回覆）

### P：Prompt Construction
```json
[
  ...完整 history（含 get_temperature 與 get_wind 的 tool result）
]
```

### call LLM API → D：final response

### R：assistant response
明天不太適合騎腳踏車通勤。除了有 70% 的降雨機率外，風速也偏強，通勤途中可能較不舒適；若一定要騎，建議準備雨具並留意路況。

### O：本輪輸出
明天不太適合騎腳踏車通勤。除了有 70% 的降雨機率外，風速也偏強，通勤途中可能較不舒適；若一定要騎，建議準備雨具並留意路況。

### R -.-> H（更新後）
```json
[
  {
    "role": "user",
    "content": "台北明天會下雨嗎？"
  },
  {
    "role": "assistant",
    "tool_calls": [
      {
        "name": "get_weather",
        "arguments": {
          "location": "台北",
          "date": "明天"
        }
      }
    ]
  },
  {
    "role": "tool",
    "name": "get_weather",
    "content": {
      "forecast": "多雲短暫陣雨",
      "rain_probability": 70
    }
  },
  {
    "role": "assistant",
    "content": "明天台北有較高機率下雨（約 70%），建議攜帶雨具。"
  },
  {
    "role": "user",
    "content": "那我明天適合騎腳踏車通勤嗎？"
  },
  {
    "role": "assistant",
    "tool_calls": [
      {
        "name": "get_temperature",
        "arguments": {
          "location": "台北",
          "date": "明天"
        }
      }
    ]
  },
  {
    "role": "tool",
    "name": "get_temperature",
    "content": {
      "temperature_range": "22-28°C"
    }
  },
  {
    "role": "assistant",
    "tool_calls": [
      {
        "name": "get_wind",
        "arguments": {
          "location": "台北",
          "date": "明天"
        }
      }
    ]
  },
  {
    "role": "tool",
    "name": "get_wind",
    "content": {
      "wind_speed": "28 km/h",
      "wind_level": "偏強"
    }
  },
  {
    "role": "assistant",
    "content": "明天不太適合騎腳踏車通勤。除了有 70% 的降雨機率外，風速也偏強，通勤途中可能較不舒適；若一定要騎，建議準備雨具並留意路況。"
  }
]
```

---

## 這個例子的重點

- 第 1 輪只需要 1 次 tool call（查是否下雨）
- 第 2 輪因問題更複雜，需要 2 次 tool call（查氣溫、查風速）
- 因此 tool call 次數不是固定一次，而是由問題複雜度與缺少的資訊決定