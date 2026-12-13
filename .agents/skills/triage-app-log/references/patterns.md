# 錯誤類型對照

| `category` | log 線索 | 下次查看的資料 |
| --- | --- | --- |
| `connection_timeout` | `connection timed out` | 同一時段的連線池使用量、等待時間及資料庫狀態 |
| `resource_exhaustion` | `out of memory`、`no space left` | 同一時段的記憶體及磁碟使用量 |
| `configuration_error` | `could not resolve placeholder` | 最近一次設定變更與部署時載入的變數名稱 |
| `unknown` | 只有通用的失敗訊息，或沒有 ERROR | 同一請求在其他服務留下的 log |

連線逾時是 log 中看到的現象。要判定是哪個元件出了問題，還要拿到同時段的量測資料。
