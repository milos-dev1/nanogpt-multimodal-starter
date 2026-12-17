# Chapter 1 — Multimodal AI: Concepts and Foundations

This chapter explains what makes an AI application multimodal, how an image reaches a vision-capable language model, and why image inputs need different handling from plain text.

## 1. From text-only to multimodal

A text model receives text and returns text. A multimodal model can process more than one type of input, such as text and images. A user can ask a question about a photo rather than describing every visual detail manually.

Multimodal does not mean that one model is equally good at every task. Reading small text, counting objects, recognizing a specialized diagram, and describing a scene are different challenges. Always test the model against the task you actually need.

## 2. The message contains multiple content parts

This project sends one user message containing:
- A text part with the user's question.
- An image part whose URL is a Base64 data URL.

A data URL packages a media type and encoded bytes into one string. It avoids the need to host the image at a public URL, but Base64 increases the request size. Large files can consume more bandwidth, memory, tokens, and provider capacity.

The configured model must support image input. A text-only model may reject the request or ignore the image.

## 3. The complete request lifecycle

    Browser
      | multipart image + question
      v
    FastAPI upload endpoint
      | read only up to configured limit + 1 byte
      v
    Image validation
      | allowed format, non-empty, size
      v
    Base64 data URL
      |
      v
    NanoGPT chat-completions client
      | text part + image_url part
      v
    Vision-capable model
      |
      v
    Text response
      |
      v
    Browser displays answer

Each stage has a separate responsibility. The browser collects input, the API enforces upload rules, the image helper encodes bytes, and the client communicates with NanoGPT.

## 4. Image formats and content types

The starter accepts PNG, JPEG, and WebP. The browser's file picker is only a convenience; server-side validation is still required because a client can send a request that bypasses the page.

A MIME type supplied by the browser is a claim, not proof of file contents. A stronger upload pipeline checks file signatures or decodes the image with a trusted image library. It should also limit pixel dimensions and reject malformed or decompression-bomb images.

## 5. What vision models can do

A vision-capable model may:
- Describe objects and visible relationships.
- Read some text from an image.
- Compare visual elements.
- Answer questions about a scene.
- Interpret simple charts or diagrams.

It may also miss small details, misread text, count incorrectly, or infer something that is not visible. Ask focused questions and verify important conclusions against the image or a dedicated tool.

## 6. Vision, OCR, and object detection are different

| Capability | Main purpose | Example |
|---|---|---|
| Vision-language model | Relate an image to natural-language questions | "What is happening in this photo?" |
| OCR | Extract text from an image | Read a scanned invoice |
| Object detection | Locate and classify objects | Find every car in a street image |
| Image classification | Assign labels to an image | Classify an image as indoor/outdoor |

A general vision model may perform some of these tasks, but a specialized OCR or detection system may be more measurable and reliable.

## 7. Privacy, cost, and security

Images may contain faces, identity documents, addresses, screens, or other private information. Only upload images you are comfortable sending to the configured provider. Understand the provider's retention and processing policies.

Image requests are often larger than text-only requests. Use file-size limits, avoid sending unnecessary images, and do not log raw Base64 payloads.

## 8. What this project does not do

It is not a specialized OCR system, medical image tool, object detector, image editor, or production image-storage service. It demonstrates the multimodal request format and the application boundary around image uploads.

## Check your understanding

1. Why does the model need to support image input?
2. What is a data URL?
3. Why is a browser-provided MIME type not enough validation?
4. How is OCR different from a vision-language model?
5. Why should the application avoid logging Base64 image data?

**Next:** Chapter 2 walks through the upload route, image helper, NanoGPT client, browser page, and tests.
