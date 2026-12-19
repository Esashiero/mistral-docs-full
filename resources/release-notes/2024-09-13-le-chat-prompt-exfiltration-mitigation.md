# Security mitigation in Le Chat against obfuscated prompt data exfiltration

Source: /resources/release-notes/2024-09-13-le-chat-prompt-exfiltration-mitigation

> 2024-09-13 · Security · Vibe Work

In Le Chat, we deployed a security mitigation addressing an obfuscated prompt technique that could lead to data exfiltration, responsibly reported by researchers Xiaohan Fu and Earlence Fernandes.

Exploiting the issue required users to willingly copy and paste adversarial prompts while also supplying personal data to the model. No users were impacted and no data was exfiltrated.
