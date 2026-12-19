# Model Selection Guide

Compare current Mistral models side by side. Ratings go from 0 to 5. Open a model card for its full description, features and limits.

| Model | API name | Type | Speed | Performance | Input | Output | Context | Price | License |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Z.ai GLM 5.3 Flash](/models/zai-glm-5-3-flash) | `zai-glm-5-3-flash` | Open, Generalist | 5/5 | 5/5 | text, image | reasoning, text | 1M | Input $0.15 /M Tokens<br>Cached input $0.03 /M Tokens<br>Output $0.5 /M Tokens | MIT |
| [DeepSeek V4.1 Flash 1017](/models/deepseek-v4-flash-1017) | `deepseek-v4-1-flash-1017` | Open, Generalist | 5/5 | 5/5 | text, image | reasoning, text | 1M | Input $0.3 /M Tokens<br>Cached input $0.007 /M Tokens<br>Output $1.2 /M Tokens | MIT |
| [Z.ai GLM 5.3](/models/zai-glm-5-3) | `zai-glm-5-3` | Open, Generalist | 5/5 | 5/5 | text | reasoning, text | 1M | Input $1.4 /M Tokens<br>Cached input $0.14 /M Tokens<br>Output $4.4 /M Tokens | MIT |
| [Shieldstral 1.0](/models/shieldstral-1-0) |  | Labs, Specialist |  |  | text, image | text | 32k |  | Apache 2.0 |
| [Timestral 1.0 209M](/models/timestral-1-0-209m) |  | Premier, Specialist |  |  | timeseries | timeseries | 32K |  | Modified MIT |
| [Timestral 1.0 123M](/models/timestral-1-0-123m) |  | Premier, Specialist |  |  | timeseries | timeseries | 32K |  | Modified MIT |
| [Timestral 1.0 28M](/models/timestral-1-0-28m) |  | Premier, Specialist |  |  | timeseries | timeseries | 32K |  | Modified MIT |
| [Timestral 1.0 5M](/models/timestral-1-0-5m) |  | Premier, Specialist |  |  | timeseries | timeseries | 32K |  | Modified MIT |
| [Voxtral Mini Transcribe 3](/models/voxtral-mini-transcribe-3-0) | `voxtral-mini-transcribe-3-0` | Premier, Specialist | 4/5 | 4/5 | audio | text | 32k | Input $0.0035 /Min |  |
| [Voxtral Small Transcribe 3](/models/voxtral-small-transcribe-3-0) | `voxtral-small-transcribe-3-0` | Premier, Specialist | 3.5/5 | 4.5/5 | audio | text | 32k | Input $0.004 /Min |  |
| [Voxtral Mini Transcribe Realtime 3](/models/voxtral-mini-transcribe-realtime-3-0) | `voxtral-mini-transcribe-realtime-3-0` | Premier, Specialist | 4.5/5 | 4/5 | audio | text | -- | Input $0.008 /Min |  |
| [Voxtral TTS 3](/models/voxtral-mini-tts-3-0) | `voxtral-mini-tts-3-0` | Premier, Specialist | 4.5/5 | 4/5 | text, audio | audio |  | Input $13 /M Chars |  |
| [Mistral Small 4](/models/mistral-small-4-0-26-03) | `mistral-small-2603` | Open, Generalist | 4/5 | 3.5/5 | text, image | reasoning, text | 256k | Input $0.15 /M Tokens<br>Output $0.6 /M Tokens | Apache 2.0 |
| [Mistral Large 4](/models/mistral-large-4-0) | `mistral-large-4` | Open, Generalist | 5/5 | 4/5 | text, image | reasoning, text | 1M | Input $0.7 /M Tokens<br>Cached input $0.07 /M Tokens<br>Output $2.1 /M Tokens | Mistral Ecosystem Open Weight License |
| [OCR 4.1](/models/ocr-4-1) | `mistral-ocr-4-1` | Premier, Specialist | 4/5 | 4/5 | image, document | text, image |  | Input $4 /1000 Pages<br>Input $5 /1000 Annotated Pages |  |
| [OCR 3](/models/ocr-3-25-12) | `mistral-ocr-2512` | Premier, Specialist | 4/5 | 3/5 | image, document | text, image |  | Input $2 /1000 Pages<br>Input $3 /1000 Annotated Pages |  |
| [Codestral](/models/codestral-25-08) | `codestral-2508` | Premier, Specialist | 3/5 | 4/5 | text | text | 128k | Input $0.3 /M Tokens<br>Output $0.9 /M Tokens |  |
| [Codestral Embed](/models/codestral-embed-25-05) | `codestral-embed-2505` | Premier, Specialist | 4/5 | 4/5 | text | embeddings | 8k | Input $0.15 /M Tokens |  |
| [Ministral 3 14B](/models/ministral-3-14b-25-12) | `ministral-14b-2512` | Open, Generalist | 3/5 | 2/5 | text, image | text | 256k | Input $0.2 /M Tokens<br>Output $0.2 /M Tokens | Apache 2.0 |
| [Ministral 3 8B](/models/ministral-3-8b-25-12) | `ministral-8b-2512` | Open, Generalist | 3/5 | 2/5 | text, image | text | 256k | Input $0.15 /M Tokens<br>Output $0.15 /M Tokens | Apache 2.0 |
| [Ministral 3 3B](/models/ministral-3-3b-25-12) | `ministral-3b-2512` | Open, Generalist | 4/5 | 1/5 | text, image | text | 256k | Input $0.1 /M Tokens<br>Output $0.1 /M Tokens | Apache 2.0 |
| [Voxtral Small](/models/voxtral-small-25-07) | `voxtral-small-2507` | Open, Specialist | 3/5 | 3/5 | audio, text | text | 32k | Input $0.004 /Min<br>Input $0.1 /M Tokens<br>Output $0.4 /M Tokens | Apache 2.0 |
| [Mistral Moderation 2](/models/mistral-moderation-26-03) | `mistral-moderation-2603` | Premier, Specialist | 5/5 | 3.5/5 | text | scores | 128k | Free<br>$0 /M Tokens |  |
| [Mistral Embed](/models/mistral-embed-23-12) | `mistral-embed-2312` | Premier, Specialist | 4/5 | 2/5 | text | embeddings | 8k | Input $0.1 /M Tokens |  |
