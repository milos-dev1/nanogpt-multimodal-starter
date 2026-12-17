# Chapter 2 — Build the NanoGPT Multimodal Starter

This chapter connects the concepts to the code and explains how to test the image-question-answering flow.

## 1. Install

Use Python 3.10 or newer.

    git clone https://github.com/milos-dev1/nanogpt-multimodal-starter.git
    cd nanogpt-multimodal-starter
    python3 -m venv .venv
    source .venv/bin/activate
    # Windows PowerShell: .venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    pip install -e ".[dev]"
    cp .env.example .env

Set the NanoGPT API key in .env. Choose a vision-capable model available to your account.

## 2. Understand the project structure

    app/
      config.py       Provider settings and maximum image size
      images.py       Image checks and Base64 data URL encoding
      client.py       NanoGPT multimodal HTTP request
      main.py         FastAPI route and browser page
      static/         Upload form and browser JavaScript
    tests/
      test_images.py  Image helper tests
      test_api.py     API behavior tests

The image helper does not know about HTTP. The provider client does not know about FastAPI. This separation makes the code easier to test and change.

## 3. Milestone A — Configure a vision model

The model name is configurable because model availability can differ by account and provider. Do not assume that a model which supports text chat also supports image input.

If a request fails with a model capability error, verify the model's current documentation and account availability before changing the application code.

## 4. Milestone B — Accept an image upload

File: app/main.py.

The browser submits a multipart request containing the image and a question. FastAPI reads a bounded number of bytes: the configured maximum plus one extra byte. That extra byte lets the application detect an oversized upload without reading the entire file.

The route receives a content type from the upload request. Treat it as untrusted input; the browser can claim a file is an image even if the bytes are not a valid image.

## 5. Milestone C — Validate and encode the image

File: app/images.py.

The helper checks the allowed MIME types, rejects empty data, and enforces the maximum byte size. It then Base64-encodes the bytes and creates a data URL.

This is the boundary between raw uploaded bytes and the representation sent to the model. A stronger production implementation should also inspect file signatures and decode the image to verify that it is well formed.

## 6. Milestone D — Build the NanoGPT request

File: app/client.py.

The client sends a chat-completions request. The user message contains a text content item and an image_url content item. The image_url is the Base64 data URL produced by the helper.

The client extracts the model's text response and reports an unexpected response structure as an error. The API key remains in the backend and is never sent to browser code.

## 7. Milestone E — Connect the browser

File: app/static/index.html.

The page lets a learner select an image, enter a question, submit the form, and display the returned answer. The browser does not call NanoGPT directly. It calls FastAPI, which owns provider credentials and validation.

## 8. Run the app

    uvicorn app.main:app --reload

Open http://127.0.0.1:8000. Select a small PNG, JPEG, or WebP image and ask a focused question such as "What text is visible on the sign?"

## 9. Run tests

    pytest -q

The tests cover:
- Data URL creation.
- Unsupported media types.
- Empty and oversized image data.
- Basic API route behavior.

The tests do not call the live model or require API credits. A manual provider smoke test is separate and requires a valid key and compatible model.

## 10. Suggested Git commit learning sequence

Study the history in this order:
1. Project scaffold and settings.
2. Image validation and encoding helper.
3. NanoGPT vision client.
4. FastAPI upload endpoint.
5. Browser upload and answer display.
6. Unit/API tests.
7. Documentation and cleanup.

Each commit should introduce one understandable responsibility. Run tests after each milestone.

## 11. Experiments

1. Ask the same question about two different images.
2. Compare a broad description prompt with a specific question.
3. Test an image containing small printed text.
4. Try a transparent PNG and a large image.
5. Record cases where the model guesses or misses a visible detail.
6. Add image signature validation and tests.
7. Add a maximum pixel-dimension rule.

## 12. Limitations and production considerations

This starter stores no history and has no authentication. A production service needs authentication, rate limits, request timeouts, structured logging, safer provider-error classification, retention controls, and explicit upload limits.

Do not store uploaded images unless there is a clear product requirement and a retention policy. Do not expose this demo publicly as a hardened image-analysis service.

You have completed the starter when you can upload an image, ask a question, understand the text-plus-image request format, explain the validation boundary, and run the tests without a live model call.
