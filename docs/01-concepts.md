# Chapter 1 — Multimodal AI Basics

## From text-only to multimodal
A text model receives words and returns words. A multimodal model can process more than one kind of input, such as text and images. A user can ask a question about a photo rather than trying to describe every visual detail manually.

## Message structure
The API request in this project sends one user message containing two parts:
- a text part with the question;
- an image part whose URL is a Base64 data URL.

A data URL packages a media type and encoded bytes into one string. It avoids needing to host the image at a public URL, but it increases request size and is not ideal for very large files.

## The request flow
1. Browser sends a multipart upload to FastAPI.
2. The API reads a bounded number of bytes.
3. The image helper checks type, emptiness, and size.
4. The bytes become a data URL.
5. The NanoGPT client sends text plus image to a vision-capable model.
6. The browser displays the model's response.

## Vision model behavior
A vision model may describe objects, read some visible text, compare visual elements, or answer questions about a scene. It can still miss details, misread text, or confidently infer something that is not visible. Ask precise questions and verify important conclusions.

## Privacy and cost
Images may contain faces, documents, addresses, or other private information. Only upload images you are comfortable sending to the configured provider. Image inputs can consume more tokens and cost more than short text prompts.

## What this project is not
It is not a specialized OCR system, medical image tool, object detector, or image editor. Those tasks need dedicated validation and often specialized models.
