---
id: ATL047
type: Category Overview
title: "Document & OCR - Overview"
description: "Tools for extracting structured text from documents - PDFs, scanned images, screenshots - and converting them into formats LLMs can work with."
category: Document & OCR
tier: Situational
last-reviewed: 2026-11-10
tags: [overview, ocr, document, pdf]
---

# 12 Document & OCR - overview

Tools for extracting structured text from documents - PDFs, scanned images, screenshots - and converting them into formats LLMs can work with.

---

## The problem this category solves

The world runs on PDFs. PDFs are terrible for AI. They mix text, images, tables, columns, headers, footnotes, and scanned pages in ways that defeat naive text extraction. Bad extraction = bad RAG, bad summaries, bad everything downstream.

This category fixes that. Modern OCR + document parsing tools handle PDFs (scanned or native), extract structured markdown or JSON, preserve table structure, and recognize layout.

---

## The field in 2026

*Update 2026-11-10: Marker and Surya moved to the datalab-to GitHub org and relicensed their code to Apache 2.0 (weights under a modified OpenRAIL-M). MinerU replaced AGPL v3 with Apache 2.0 plus extra terms (see its LICENSE.md). Docling moved to docling-project/docling.*

**Marker is the new standard.** PDF to clean markdown, handles equations and tables, runs locally, fast. Line of Ten's pick for the "I have a folder of PDFs and want them as text" workflow.

**Surya** is the open OCR engine many tools build on (including Marker for some operations). Strong layout detection, multilingual, good with scanned docs.

**Docling** is IBM's open document conversion library. Strong on layout, supports PowerPoint and Word.

**MinerU** is from ShangHai AI Lab. Excellent on academic papers - formulas, tables, references.

**Tesseract + LLM cleanup** is the old-school approach. Tesseract for OCR, then an LLM to clean up the noisy output. Still works for some cases but newer tools are better integrated.

**Typical use:** research processing. Convert research papers, reports and PDFs into clean markdown to feed into [[08 RAG & Knowledge/AnythingLLM|AnythingLLM]], or to use as context when drafting an article.

---

## Start here

- **Have PDFs you want as markdown?** Use [[Marker]]
- **Need OCR for scanned/image documents?** Use Surya (homepage below) or Marker
- **Working with PowerPoint or Word files too?** Use Docling (homepage below)
- **Academic papers with formulas?** Use MinerU (homepage below)

---

## The full field

| Tool | Difficulty | Platforms | License | Line of Ten pick? | One-line take |
|---|---|---|---|---|---|
| [[Marker]] | 2 | All | Apache 2.0 (code) / OpenRAIL-M variant (weights) | **Yes - in-production** | PDF to markdown. Best general-purpose pick. |
| **Surya** | 3 | All | Apache 2.0 (code) / OpenRAIL-M variant (weights) | On-radar | Strong OCR + layout. Multilingual. [Homepage](https://github.com/datalab-to/surya) |
| **Docling** | 3 | All | MIT | On-radar | IBM's tool. Supports more formats. [Homepage](https://github.com/docling-project/docling) |
| **MinerU** | 3 | All | Apache 2.0 plus extra terms (licence needed above 100M MAU or $20M monthly revenue; attribution for online services) | On-radar | Academic paper specialist. [Homepage](https://github.com/opendatalab/MinerU) |
| **Unstructured** | 3 | All (Python library) | Apache 2.0 | No (library, not app) | Many-format ingestion library. [Homepage](https://unstructured.io) |
| **Tesseract** | 2 | All | Apache 2.0 | No (classical OCR, no AI layout) | The classic OCR engine. [Homepage](https://github.com/tesseract-ocr/tesseract) |
| **PaddleOCR** | 3 | All | Apache 2.0 | No | Baidu's OCR, very capable multilingual. [Homepage](https://github.com/PaddlePaddle/PaddleOCR) |

---

## Field watch - emerging

- **Reducto** and **LlamaParse** are cloud leaders worth knowing about
- **olmOCR** - Allen AI's open OCR with vision-language model approach
- **GOT-OCR 2.0** - recent vision-LLM-based OCR with strong results

---

## Last reviewed

2026-11-10.
