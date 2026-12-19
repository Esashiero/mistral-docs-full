# Troubleshoot audio and OCR

Source: /resources/troubleshoot/studio-audio-ocr

> Fix common problems with speech to text, text to speech, audio in chat, voice agents, and Mistral OCR.

Find your symptom, then follow its fix. For problems that apply to every product, such as API key, billing, and rate limit errors, refer to [Troubleshooting](/resources/troubleshoot).

### Speech to text

These problems occur with file transcription and realtime transcription sessions.

#### File transcription errors

**Requests fail with 400 'Word-level segments are not enabled for this model'**

**Applies to:** Studio

**Cause:** The request sets `timestamp_granularities` to `word`. Timestamps are available per segment only.

**Fix:** Set `timestamp_granularities` to `segment`.

For more information, refer to [Timestamps](/studio/audio/speech-to-text/transcribe-files#timestamps).

**Requests fail with 422 when diarize is set without segment timestamps**

**Applies to:** Studio

**Cause:** The request sets `diarize` to `true` without segment timestamps.

**Fix:** Add `timestamp_granularities=segment` to the request.

For more information, refer to [Diarization errors](/studio/audio/speech-to-text/diarize-speakers#errors).

**Requests fail with 400 'maximum context length'**

**Applies to:** Studio

**Cause:** The audio and the `context_bias` entries together are over the model's context window. The API doesn't shorten the list: the request fails.

**Fix:** Shorten the `context_bias` list to the terms and the text that matter.

For more information, refer to [Context bias limits and errors](/studio/audio/speech-to-text/bias-context-and-vocabulary#limits-and-errors).

#### Realtime session errors

**The WebSocket handshake fails with HTTP 403**

**Applies to:** Studio

**Cause:** The `model` in the connection URL isn't a realtime model that you can use.

**Fix:** Set `model` to `voxtral-mini-transcribe-realtime-3` in the connection URL.

For more information, refer to [Connect to a session](/studio/audio/speech-to-text/transcribe-in-realtime#connect-to-a-session).

**The session returns 'target_streaming_delay_ms must be one of the trained values'**

**Applies to:** Studio

**Cause:** The `target_streaming_delay_ms` value isn't one of the accepted values.

**Fix:** Use a multiple of 80 from 80 to 1200, or 2400. Start with 480, which balances latency and accuracy.

For more information, refer to [Control latency](/studio/audio/speech-to-text/transcribe-in-realtime#control-latency).

**Error message contains 'Extra inputs are not permitted'**

**Applies to:** Studio

**Cause:** The session received a field that it doesn't accept, such as a configuration name in `turn_detection`.

**Fix:** Remove the field. To use a configuration, such as Aggressive, send its values in `turn_detection`.

For more information, refer to [Common configurations](/studio/audio/speech-to-text/turn-detection#common-configurations).

#### Missing transcript or fields

**The segments list is empty in the file transcription response**

**Applies to:** Studio

**Cause:** The request doesn't ask for segment timestamps.

**Fix:** Add `timestamp_granularities=segment` to the request.

For more information, refer to [Timestamps](/studio/audio/speech-to-text/transcribe-files#timestamps).

**Every segment has speaker_id set to null**

**Applies to:** Studio

**Cause:** Diarization is off.

**Fix:** Set `diarize` to `true` in a request with segment timestamps.

For more information, refer to [Turn on diarization](/studio/audio/speech-to-text/diarize-speakers#turn-on-diarization).

**No transcription.text.delta events arrive in a realtime session with diarization on**

**Applies to:** Studio

**Cause:** With diarization on, the session sends `transcription.segment` events instead of `transcription.text.delta` events.

**Fix:** Read the text and the speaker label from each `transcription.segment` event.

For more information, refer to [Realtime diarization](/studio/audio/speech-to-text/diarize-speakers#realtime).

**Realtime transcript is missing when audio_format doesn't match the audio sent**

**Applies to:** Studio

**Cause:** The `audio_format` in `session.update` doesn't match the encoding or the sample rate of the audio that you send.

**Fix:** Set `audio_format` to the encoding and the sample rate of your audio.

For more information, refer to [Realtime transcription session fields](/studio/audio/speech-to-text/transcribe-in-realtime#session-fields).

**Realtime transcript is missing when input_audio.end isn't sent**

**Applies to:** Studio

**Cause:** The client didn't send `input_audio.end` after the last audio chunk.

**Fix:** Send `input_audio.end` when the audio stops, then wait for `transcription.done`, which holds the full transcript.

For more information, refer to [Finish the session](/studio/audio/speech-to-text/transcribe-in-realtime#finish-the-session).

**The text field is empty in the file transcription response**

**Applies to:** Studio

**Cause:** The recording has no speech, or it's in a format the API can't read.

**Fix:** Check that the file plays and that its format is supported.

For more information, refer to [Transcription input](/studio/audio/specs-and-limits/audio-formats#transcription-input).

#### Inaccurate transcripts

**Names, brands, product names, or jargon are misspelled in the transcript**

**Applies to:** Studio

**Cause:** The model hears sounds, not spellings, and nothing in the audio says that a word is a product name.

**Fix:** List each term as a keyphrase in `context_bias`.

For more information, refer to [Bias with keyphrases](/studio/audio/speech-to-text/bias-context-and-vocabulary#bias-with-keyphrases).

**A term is still wrong in realtime with only free-form context_bias text**

**Applies to:** Studio

**Cause:** In realtime sessions, free-form text alone might not fix a term that a keyphrase fixes.

**Fix:** Add the term to `context_bias` as its own keyphrase.

For more information, refer to [Add free-form text](/studio/audio/speech-to-text/bias-context-and-vocabulary#add-free-form-text).

**Words are transcribed in the wrong language**

**Applies to:** Studio

**Cause:** Without `language`, the model detects the language of the recording, and the detection can be wrong.

**Fix:** Set `language` to the language of the recording.

For more information, refer to [Pin the language](/studio/audio/speech-to-text/transcribe-files#pin-the-language).

**The realtime transcript has too many errors**

**Applies to:** Studio

**Cause:** A short streaming delay gives the model less context before it writes each word.

**Fix:** Raise `target_streaming_delay_ms`. The text is then more accurate, but arrives later.

For more information, refer to [Control latency](/studio/audio/speech-to-text/transcribe-in-realtime#control-latency).

#### Speaker labels

**A speaker with a reference clip shows a generic label, such as speaker_3**

**Applies to:** Studio

**Cause:** The clip doesn't match the voice in the recording, for example a clip of a different person who sounds alike.

**Fix:** Use a clip of the same person, recorded in conditions close to the audio that you transcribe.

For more information, refer to [Naming speakers with reference clips](/studio/audio/concepts/speakers-and-diarization#naming-speakers-with-reference-clips).

**The same person has a different label in two recordings**

**Applies to:** Studio

**Cause:** Labels only hold within one transcript or session.

**Fix:** Name the speaker with a reference clip in each request.

For more information, refer to [Read speaker labels](/studio/audio/speech-to-text/diarize-speakers#read-speaker-labels).

#### Slow results

**Realtime text appears too long after the words are spoken**

**Applies to:** Studio

**Cause:** The streaming delay is long.

**Fix:** Lower `target_streaming_delay_ms`. The text then arrives sooner, but is less accurate.

For more information, refer to [Control latency](/studio/audio/speech-to-text/transcribe-in-realtime#control-latency).

**Users wait for the whole transcript of a long file**

**Applies to:** Studio

**Cause:** Without streaming, the response arrives after the whole file is transcribed.

**Fix:** Stream the response to show the text as it arrives. Streaming doesn't make the transcription itself faster.

For more information, refer to [Stream the response](/studio/audio/speech-to-text/transcribe-files#stream-the-response).

**An agent answers long after the user stops speaking**

**Applies to:** Studio

**Cause:** Turn detection waits for a minimum silence, set in `min_silence_ms`, before it ends the turn.

**Fix:** Lower `min_silence_ms`, or start from the Aggressive configuration. Turns then end sooner, with more cut-offs.

For more information, refer to [Common configurations](/studio/audio/speech-to-text/turn-detection#common-configurations).

#### Turn detection

**The turn ends during a pause while the user is still speaking**

**Applies to:** Studio

**Fix:** Lower `end_threshold`, or increase `min_silence_ms`. The reply then comes later.

For more information, refer to [Tune thresholds](/studio/audio/speech-to-text/turn-detection#tune-thresholds).

**The turn takes too long to end after a long pause**

**Applies to:** Studio

**Fix:** Decrease `end_timeout_ms` to cap the longest wait.

For more information, refer to [Tune thresholds](/studio/audio/speech-to-text/turn-detection#tune-thresholds).

**Turns start on background noise**

**Applies to:** Studio

**Fix:** Raise `start_threshold`, so that turns start less easily.

For more information, refer to [Tune thresholds](/studio/audio/speech-to-text/turn-detection#tune-thresholds).

**Too many turn.eager_end events arrive**

**Applies to:** Studio

**Fix:** Lower `eager_end_threshold`. A `turn.eager_end` followed by `turn.resume` at a pause between sentences is expected.

For more information, refer to [Tune thresholds](/studio/audio/speech-to-text/turn-detection#tune-thresholds).

**The last words of a turn arrive after turn.end**

**Applies to:** Studio

**Cause:** The transcript runs behind the turn events, so the last words of a turn arrive in the `transcription.text.delta` events that follow `turn.end`.

**Fix:** Keep appending text deltas to the turn after `turn.end`. Close the turn's text after the streaming delay has passed, or when the next `turn.start` arrives.

For more information, refer to [The last words arrive after the turn event](/studio/audio/speech-to-text/turn-detection#the-last-words-arrive-after-the-turn-event).

### Text to speech

These problems occur with speech requests, streamed speech, realtime speech sessions, and cloned voices.

#### Request errors

**Requests fail with 404 Voice 'x' not found**

**Applies to:** Studio

**Cause:** The `voice_id` doesn't match a preset voice or a voice saved in your workspace.

**Fix:** Use the slug of a preset voice, such as `gb_jane_neutral`, or the ID that the API returned when you saved the voice.

For more information, refer to [Use a voice ID](/studio/audio/text-to-speech/voices#use-a-voice-id).

**Requests fail with 422 'Extra inputs are not permitted'**

**Applies to:** Studio

**Cause:** The request has a misspelled or unknown field name, such as `instructions` instead of `instruction`.

**Fix:** Correct the field name, for example `instruction`, singular.

For more information, refer to [Style instruction limits and errors](/studio/audio/text-to-speech/style-instructions#limits-and-errors).

**Requests fail when the expressiveness value is out of range**

**Applies to:** Studio

**Cause:** The `expressiveness` value is outside the accepted range.

**Fix:** Use a value from `1.0` to `5.0`.

For more information, refer to [Expressiveness](/studio/audio/text-to-speech/generate-speech#expressiveness).

**Requests fail with 422, and the message lists the accepted phonemes**

**Applies to:** Studio

**Cause:** A phoneme in `phoneme_hints` isn't in the accepted list.

**Fix:** Replace the phoneme with one from the list in the error message.

For more information, refer to [Custom pronunciation limits and errors](/studio/audio/text-to-speech/custom-pronunciation#limits-and-errors).

**Requests fail with 400 'Failed to load audio file. Verify that the given file is valid mp3 or wav'**

**Applies to:** Studio

**Cause:** The `ref_audio` recording is a URL, or isn't an MPEG-1 Audio Layer III (MP3) or Waveform Audio File Format (WAV) file.

**Fix:** Send the recording itself, Base64-encoded, as an MP3 or WAV file.

For more information, refer to [Prepare a reference clip](/studio/audio/text-to-speech/voice-cloning#prepare-a-reference-clip).

**The Playground shows 'Failed to generate audio' and delivers no clip**

**Applies to:** Studio

**Cause:** Content marking is on for your Organization, and Mistral couldn't sign the audio. Studio delivers no clip, and you aren't charged.

**Fix:** Wait a moment, then try again. If the error continues, contact support.

For more information, refer to [What happens when a clip can't be marked](/studio/governance/content-marking#what-happens-when-a-clip-can-t-be-marked).

#### Pronunciation and delivery

**A name, a brand, or an acronym is mispronounced**

**Applies to:** Studio

**Cause:** Without a hint, the voice guesses the pronunciation from the spelling.

**Fix:** Give the word its phonemes in `phoneme_hints`.

For more information, refer to [Define a pronunciation](/studio/audio/text-to-speech/custom-pronunciation#define-a-pronunciation).

**The speech sounds flat, or the emotion is too faint**

**Applies to:** Studio

**Fix:** Add an emotion tag before the text. If the emotion is still faint, raise `expressiveness`.

For more information, refer to [Expressiveness](/studio/audio/text-to-speech/generate-speech#expressiveness).

**The speech sounds forced or exaggerated**

**Applies to:** Studio

**Cause:** A high `expressiveness` value trades voice similarity and stability for stronger delivery.

**Fix:** Lower `expressiveness`.

For more information, refer to [Expressiveness](/studio/audio/text-to-speech/generate-speech#expressiveness).

**A tag has no audible effect**

**Applies to:** Studio

**Cause:** The tag value isn't in the supported list. The API doesn't reject the tag, and the tag isn't spoken.

**Fix:** Use a value from the supported emotions or the pace tags.

For more information, refer to [Unsupported values](/studio/audio/text-to-speech/emotion-tags#unsupported-values).

**The audio stops early in a sentence that has an emotion tag**

**Applies to:** Studio

**Cause:** A tag before a long sentence can end the audio early, at a comma.

**Fix:** Keep tagged sentences short, or split a long sentence in two.

For more information, refer to [Tag an emotion](/studio/audio/text-to-speech/emotion-tags#tag-an-emotion).

#### Streaming and realtime

**The listener waits for the whole audio before anything plays**

**Applies to:** Studio

**Cause:** Without streaming, a speech request returns the audio after all of it is generated.

**Fix:** Set `stream` to `true` in the request, and play each chunk as it arrives.

For more information, refer to [Stream a request](/studio/audio/text-to-speech/stream-speech#stream-a-request).

**Nothing plays until the stream ends, even with streaming on**

**Applies to:** Studio

**Cause:** Your client reads the full response before it passes the audio to the player.

**Fix:** Decode each `speech.audio.delta` event as it arrives, and pass the bytes at once to a player that accepts a stream.

For more information, refer to [Play audio as it arrives](/studio/audio/text-to-speech/stream-speech#play-audio-as-it-arrives).

**Playback has gaps or stutters**

**Applies to:** Studio

**Cause:** The player buffer runs out before the next chunk arrives.

**Fix:** Increase the player buffer, and test playback on the network that your users have.

For more information, refer to [Play audio as it arrives](/studio/audio/text-to-speech/stream-speech#play-audio-as-it-arrives).

**A file saved from streamed speech doesn't play**

**Applies to:** Studio

**Cause:** The chunks were saved out of order, or one chunk is missing.

**Fix:** Decode every `speech.audio.delta` event, and append the chunks to the file in the order they arrive.

For more information, refer to [How streaming works](/studio/audio/text-to-speech/stream-speech#how-streaming-works).

**No audio arrives after sending text in a realtime speech session**

**Applies to:** Studio

**Cause:** You sent `input_text.append` but never `input_text.flush` or `input_text.end`. The server doesn't flush automatically on pauses, spaces, or punctuation.

**Fix:** Send `input_text.flush` when the text of a generation is complete, or `input_text.end` to finish the input and close the connection.

For more information, refer to [Send text and receive audio](/studio/audio/text-to-speech/speak-in-realtime#send-text-and-receive-audio).

**The server rejects session.update during a generation**

**Applies to:** Studio

**Cause:** You sent `session.update` during an active generation.

**Fix:** Update the session settings before input starts, or after all pending generations finish with no unflushed input.

For more information, refer to [Realtime speech session fields](/studio/audio/text-to-speech/speak-in-realtime#session-fields).

**The saved WAV file doesn't play**

**Applies to:** Studio

**Cause:** The file holds several generations, and each generation has its own WAV header.

**Fix:** Save each generation to a separate file, or use a format without headers, such as `pcm`.

For more information, refer to [Finish a generation](/studio/audio/text-to-speech/speak-in-realtime#finish-a-generation).

#### Cloned voices

**The cloned voice carries background noise or the recording's mood**

**Applies to:** Studio

**Cause:** A clone copies more than the voice. It also picks up the delivery of the recording, such as its emotion and pace, and the way it sounds, such as background noise and the microphone.

**Fix:** Record a clean clip of one speaker, in the delivery style that the cloned voice must have.

For more information, refer to [Kinds of voices](/studio/audio/concepts/voices#kinds-of-voices).

**The cloned voice sounds different from one request to the next**

**Applies to:** Studio

**Cause:** Each request clones the voice from the clip that it receives, so a different clip gives a different voice.

**Fix:** Save the voice once, and pass its ID in every request.

For more information, refer to [Save a cloned voice](/studio/audio/text-to-speech/voice-cloning#save-a-cloned-voice).

### Audio in chat and voice agents

These problems occur with audio in chat completions and with the Voice Agents SDK.

**The answer rephrases what was said instead of quoting it**

**Applies to:** Studio

**Cause:** A chat model answers your instruction. It doesn't return a word-for-word transcript.

**Fix:** For the exact words, use [File transcription](/studio/audio/speech-to-text/transcribe-files).

For more information, refer to [Audio in chat completions](/studio/audio/audio-in-chat).

**Requests with audio fail with 429 Rate limit exceeded**

**Applies to:** Studio

**Cause:** The request body that carries the audio in `input_audio` is over the limit for audio in chat completions.

**Fix:** Send a shorter recording, so that the request body is smaller.

For more information, refer to [Limits for audio in chat completions](/studio/audio/specs-and-limits/limits#audio-in-chat-completions).

**The SDK installs but doesn't capture or play audio**

**Applies to:** Studio

**Cause:** The SDK needs native audio tools that you install separately: PortAudio for Python, and SoX and FFmpeg for JavaScript and TypeScript.

**Fix:** Install PortAudio for Python, or SoX and FFmpeg for JavaScript and TypeScript. For Python, include the `voice-agents` extra when you install the SDK.

For more information, refer to [Install audio tools and the SDK](/studio/audio/voice-agents/quickstarts#install-audio-tools-and-the-sdk).

**The answer ignores part of an MP3 recording**

**Applies to:** Studio

**Cause:** Part of the MP3 recording isn't read.

**Fix:** Send the recording as WAV.

For more information, refer to [Audio formats for chat completions](/studio/audio/specs-and-limits/audio-formats#audio-in-chat-completions).

### Mistral OCR

These problems occur with optical character recognition (OCR) requests, OCR batch jobs, and the text in Mistral OCR output.

**Requests fail with 400 'invalid_request_file' (code 3310)**

**Applies to:** Studio

**Cause:** The `file_id` doesn't exist or was deleted, the API can't fetch the document URL, or the API can't decode the file. The `message` says which.

**Fix:** Check the file ID or URL, or upload the file again.

For more information, refer to [Common error codes](/resources/error-glossary#common-error-codes).

**Batch job creation fails with HTTP 400 and an HTML body**

**Applies to:** Studio

**Cause:** The job creation request is over its own size limit, which is much smaller than the batch file limits. Inline requests that carry documents as Base64 data URIs often exceed it.

**Fix:** Move the requests to a JSON Lines (JSONL) batch file, upload it with `purpose` set to `batch`, and pass its ID in `input_files`. As an alternative, send each document as a public URL instead of Base64.

For more information, refer to [Send Base64 documents in a batch file](/studio/document-processing/process-documents#send-base64-documents-in-a-batch-file).

**OCR requests fail with 429 rate_limited (code 1300)**

**Applies to:** Studio

**Cause:** Your requests exceeded one of the two Mistral OCR rate limits: pages per minute or requests per minute. A long PDF uses more of the pages limit than a single image.

**Fix:** Retry with exponential backoff, and slow down before `x-ratelimit-remaining-ocr-pages-minute` reaches `0`. If `x-ratelimit-limit-ocr-pages-minute` is `0`, retrying doesn't help: check your limits on **API › Rate limits** in the [Admin Panel](https://admin.mistral.ai/plateforme/limits). For high-volume workloads, use the Batch API, which doesn't count against these limits.

For more information, refer to [Handle Mistral OCR rate limit errors](/studio/document-processing/process-documents#handle-mistral-ocr-rate-limit-errors).

**Blank pages return invented text**

**Applies to:** Studio

**Cause:** Mistral OCR can return text for a page that is blank or nearly blank. The page's confidence score can still be high, but its `blocks` list is empty.

**Fix:** Remove blank pages before you send the document, or skip them with the `pages` parameter. Keep `include_blocks` at its default, `true`, then drop the pages whose `blocks` list is empty before you index or process the text.

For more information, refer to [Skip blank pages](/studio/document-processing/process-documents#skip-blank-pages).

**Tables are merged into text or have values in the wrong cells**

**Applies to:** Studio

**Cause:** By default, tables stay inline in the page's Markdown, and a Markdown table can't hold merged cells or headers on several rows.

**Fix:** Set `table_format` to `html` to return each table separately, with merged cells kept as `rowspan` and `colspan` attributes. For values you must get right, such as totals or IDs, use a document annotation with a JSON schema instead of parsing them from the table.

For more information, refer to [Get complete tables](/studio/document-processing/process-documents#get-complete-tables).

**Handwriting is garbled or missing**

**Applies to:** Studio

**Cause:** Handwritten fields, signatures, and margin notes are harder for Mistral OCR to read than printed text.

**Fix:** Scan handwritten documents at 150 to 200 dots per inch (DPI), and define the fields you need in a document annotation schema. Set `confidence_scores_granularity` to `word`, and send words with low scores to human review.

For more information, refer to [Improve handwriting results](/studio/document-processing/process-documents#improve-handwriting-results).

**Tables or text are missing from sideways scans**

**Applies to:** Studio

**Cause:** The content is skewed or sideways on the page, as in a skewed or sideways scan. Landscape pages, and portrait pages with a rotation flag, don't cause this problem.

**Fix:** Straighten (deskew) the scanned pages, then run OCR again on the pages that lost content with the `pages` parameter. Don't rotate landscape pages or portrait pages with a rotation flag: rotation makes the result worse.

For more information, refer to [Straighten sideways or skewed scans](/studio/document-processing/process-documents#straighten-sideways-or-skewed-scans).

**Hidden text appears in the output**

**Applies to:** Studio

**Cause:** Mistral OCR returns all the text in a document, and doesn't filter or sanitize it. This includes text that is hidden when the document is displayed or printed, such as text in the same color as the background.

**Fix:** Check the blocks and the confidence scores of each page for unexpected content. Before you pass the output to a model or an application, check it the same way as any other untrusted input.

For more information, refer to [Hidden text in Mistral OCR output](/studio/document-processing#hidden-text-in-mistral-ocr-output).

If your problem isn't on this page, [contact support](https://help.mistral.ai/en/articles/347458-how-do-i-contact-support) with the request ID, the model ID, and a sample of the audio or the document.
