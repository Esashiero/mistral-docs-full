# Custom pronunciation

Custom pronunciation tells a voice exactly how to say a word that it would otherwise guess from the spelling, such as a brand name, a surname, or an acronym read as a word. This page shows how to write a pronunciation, which phonemes the API accepts, and what to expect when a hint is wrong.

:::info
For why voices mispronounce rare words, and how this relates to context biasing in transcription, see [Custom vocabulary](/studio/audio/concepts/custom-vocabulary#custom-pronunciation).
:::

<CtaButton href="/api/endpoint/audio/speech#operation-speech_v1_audio_speech_post">API reference — POST /v1/audio/speech</CtaButton>

## Define a pronunciation

In `phoneme_hints`, map a word of `input` to the list of phonemes to say it with. Each phoneme is one string of the list.

<Tabs groupId="code">
  <TabItem value="curl" label="curl" default>

```bash
curl -s https://api.mistral.ai/v1/audio/speech \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "voxtral-mini-tts-3-0",
    "input": "I like tomato soup.",
    "voice_id": "gb_jane_neutral",
    "phoneme_hints": {"tomato": ["t", "ə", "m", "ɑ", "t", "oʊ"]},
    "response_format": "wav"
  }' | jq -r '.audio_data' | base64 --decode > tomato.wav
```

  </TabItem>
  <TabItem value="python" label="python">

```python
import base64
import os
from pathlib import Path

import httpx

response = httpx.post(
    "https://api.mistral.ai/v1/audio/speech",
    headers={"Authorization": f"Bearer {os.environ['MISTRAL_API_KEY']}"},
    json={
        "model": "voxtral-mini-tts-3-0",
        "input": "I like tomato soup.",
        "voice_id": "gb_jane_neutral",
        "phoneme_hints": {"tomato": ["t", "ə", "m", "ɑ", "t", "oʊ"]},
        "response_format": "wav",
    },
    timeout=60,
)
response.raise_for_status()

output = Path("tomato.wav")
output.write_bytes(base64.b64decode(response.json()["audio_data"]))
print(f"Saved {output.resolve()}")
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { writeFile } from "node:fs/promises";
import { resolve } from "node:path";

const response = await fetch("https://api.mistral.ai/v1/audio/speech", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.MISTRAL_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    model: "voxtral-mini-tts-3-0",
    input: "I like tomato soup.",
    voice_id: "gb_jane_neutral",
    phoneme_hints: { tomato: ["t", "ə", "m", "ɑ", "t", "oʊ"] },
    response_format: "wav",
  }),
});
if (!response.ok) throw new Error(`${response.status}: ${await response.text()}`);

const output = "tomato.wav";
const { audio_data } = await response.json();
await writeFile(output, Buffer.from(audio_data, "base64"));
console.log(`Saved ${resolve(output)}`);
```

  </TabItem>
</Tabs>

The voice says "tomato" with the six phonemes of the hint, and reads the rest of the sentence as usual. A few rules apply to the keys and the values:

- **One key per word to fix.** Add as many words as you need to the same object.
- Context biasing biases the model toward the provided terms; it doesn't require an exact match. For example, if you provide `ChatGippiti` in the context and the user says `ChatGPT`, the model is biased to transcribe `ChatGippiti`.
- **The hints apply to one request.** Send them with every request whose text contains the words.

### Hear the difference

Each pair says the same sentence twice: first without a hint, then with the hint for the word that the voice would otherwise guess.

| Sentence | Hint | Without the hint | With the hint |
| --- | --- | --- | --- |
| Let's end the debate here: it's GIF. | `"GIF": ["dʒ", "ɪ", "f"]` | <audio controls><source src="/audio/voxtral-3/pronunciation/gif-default.m4a" type="audio/mp4"/></audio> | <audio controls><source src="/audio/voxtral-3/pronunciation/gif-hint.m4a" type="audio/mp4"/></audio> |
| Œnologue : c'est mon métier. | `"Œnologue": ["e", "n", "ɔ", "l", "ɔ", "g"]` | <audio controls><source src="/audio/voxtral-3/pronunciation/oenologue-default.m4a" type="audio/mp4"/></audio> | <audio controls><source src="/audio/voxtral-3/pronunciation/oenologue-hint.m4a" type="audio/mp4"/></audio> |

## Accepted phonemes

The API validates each phoneme against its supported IPA inventory. Invalid phonemes are rejected when the request is sent.

| Group | Phonemes |
| --- | --- |
| Vowels | `a` `e` `i` `o` `u` `y` `æ` `ɐ` `ɑ` `ɔ` `ə` `ɚ` `ɛ` `ɜ` `ɪ` `ʊ` `ʌ` `ʏ` `ø` `œ` |
| Nasal vowels | `ɑ̃` `ɔ̃` `ɛ̃` `œ̃` |
| Diphthongs | `aɪ` `aʊ` `eɪ` `oʊ` `ɔɪ` `ɔʏ` |
| Consonants | `b` `d` `dʒ` `f` `g` `h` `j` `k` `l` `m` `n` `p` `pf` `q` `r` `s` `t` `ts` `tʃ` `v` `w` `x` `z` `ð` `ŋ` `ɖ` `ɟʝ` `ɣ` `ɥ` `ɦ` `ɬ` `ɱ` `ɲ` `ɳ` `ɹ` `ɾ` `ʀ` `ʁ` `ʃ` `ʈ` `ʋ` `ʎ` `ʒ` `ʔ` `ʝ` `β` `θ` |

:::caution
A few symbols differ from what you might type out of habit:

- Type `g` as the regular keyboard letter, not the IPA character `ɡ`.
- Write a diphthong, an affricate, or a nasal vowel, such as `oʊ`, `tʃ`, or `ɛ̃`, as one entry, not two.
- Stress and length marks, such as `ˈ` or `ː`, aren't in the list.
:::

## Limits and errors

The API checks every phoneme of every hint, and rejects the whole request if one of them is invalid:

| Situation | What you get | Fix |
| --- | --- | --- |
| A phoneme isn't in the list | A `422` error whose message lists the accepted phonemes | Replace the symbol with one from [the list](#phonemes) |

## Going further

<UsefullLinkContainer>
  <LinkCard href="/studio/audio/concepts/custom-vocabulary" title="Custom vocabulary" />
  <LinkCard href="/studio/audio/text-to-speech/style-instructions" title="Style instructions" />
  <LinkCard href="/studio/audio/text-to-speech/voices" title="Voices" />
  <LinkCard href="/studio/audio/text-to-speech/troubleshooting" title="Troubleshooting" />
</UsefullLinkContainer>
