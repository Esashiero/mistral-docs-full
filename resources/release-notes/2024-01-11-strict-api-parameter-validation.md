# Strict API parameter validation

Source: /resources/release-notes/2024-01-11-strict-api-parameter-validation

> 2024-01-11 · Improvement · API

We have enhanced request validation across the Mistral API to reject unknown or unsupported parameters instead of silently ignoring them.

Previously, passing an unrecognized field in an API payload would be ignored without warning, which could mask typos or misconfigured integrations. Requests containing unsupported parameters now fail fast with the error message `"Extra inputs are not permitted"`.

## What to check

- Verify that your request payloads only include documented parameters for the target endpoint.
- Update any legacy scripts or third-party wrappers that forward unsupported options.
