---
id: ATL125
type: Tool
title: "PostgreSQL"
description: "The open-source database that, with the pgvector extension, also stores embeddings and runs semantic search next to your ordinary data."
resource: https://www.postgresql.org
name: PostgreSQL
homepage: https://www.postgresql.org
repo: https://github.com/postgres/postgres
license: PostgreSQL License (Postgres and pgvector)
platforms: [macOS, Windows, Linux]
needs-gpu: false
ram: 1GB is enough to start; more for large vector indexes
difficulty: 3
interface: Server + SQL (psql, any client library); Postgres.app GUI on macOS
status: in-production
first-added: 2026-12-24
last-reviewed: 2026-12-24
tags: [database, vector-database, pgvector, rag, sql, foundation]
---

# PostgreSQL

> **What it is.** The open-source database that, with the pgvector extension, also stores embeddings and runs semantic search next to your ordinary data.

> **Why it exists.** Most retrieval setups add a separate vector database beside the database a business already has. PostgreSQL is a mature, general database. The pgvector extension adds a `vector` column type and nearest-neighbour search to it, so your documents, their embeddings and your customer or product records live in one place and one backup.

**Status.** PostgreSQL: in-production. pgvector: tested.

---

## What it does for a business

**Use it for.** The store behind a private "chat with our documents" or search tool. Keep records, notes and documents in ordinary tables, add an embedding for each, and ask for the rows closest in meaning to a question. It also does the plain database work: a contacts list, a job tracker, a product catalogue, with rules that refuse bad data. Run it on your own computer or server, and nothing leaves it.

**What it saves.** Free and open source. One database instead of a database plus a paid vector service.

**Your files.** Everything stays in the database on your machine. Embeddings are made by whatever model you choose; with a local model such as [[nomic-embed-text]], the text never leaves your computer either.

---

## Stop here if…

- You want chat-with-documents with no code. Use [[AnythingLLM]], which has its own store built in.
- You have never used SQL and do not want to learn a little. Every step here is a SQL command.
- You need more than 2,000 dimensions in an indexed `vector` column. pgvector indexes `vector` up to 2,000 dimensions, `halfvec` up to 4,000 and `bit` up to 64,000 (per https://github.com/pgvector/pgvector, checked 2026-12-24).

---

## Try it in 60 seconds

On macOS, Postgres.app is the shortest path, and it includes pgvector (per https://postgresapp.com/extensions/, checked 2026-12-24).

1. Download Postgres.app from https://postgresapp.com/downloads.html, move it to Applications, double-click it and click **Initialize**.
2. Open a terminal and run:

```bash
/Applications/Postgres.app/Contents/Versions/latest/bin/psql
```

```sql
CREATE EXTENSION vector;
CREATE TABLE items (id bigserial PRIMARY KEY, embedding vector(3));
INSERT INTO items (embedding) VALUES ('[1,2,3]'), ('[4,5,6]');
SELECT * FROM items ORDER BY embedding <-> '[3,1,2]' LIMIT 5;
```

The last line returns the rows nearest to `[3,1,2]`. The SQL is from the pgvector README.

---

## Full install

Prefer to let an AI do it? Paste this page and [[00 Install with AI|the installer instructions]] into any assistant, and it installs and sets up for you.

PostgreSQL 19 was released on 19 November 2026 (per https://www.postgresql.org, checked 2026-12-24). pgvector 1.0.0 was released on 8 December 2026 and supports Postgres 15 and newer (per https://github.com/pgvector/pgvector/blob/master/CHANGELOG.md and the README, checked 2026-12-24).

### macOS

Postgres.app (above), or Homebrew:

```bash
brew install postgresql@19
brew services start postgresql@19
brew install pgvector
```

Homebrew's `pgvector` formula adds the extension to `postgresql@19` and `postgresql@18` only (per the pgvector README, checked 2026-12-24). To put the Postgres.app tools on your PATH:

```bash
sudo mkdir -p /etc/paths.d && echo /Applications/Postgres.app/Contents/Versions/latest/bin | sudo tee /etc/paths.d/postgresapp
```

### Windows

Download the installer from https://www.postgresql.org/download/windows/. pgvector is then built with Visual Studio's C++ tools, from an `x64 Native Tools Command Prompt` run as administrator:

```cmd
set "PGROOT=C:\Program Files\PostgreSQL\19"
cd %TEMP%
git clone --branch v1.0.0 https://github.com/pgvector/pgvector.git
cd pgvector
nmake /F Makefile.win
nmake /F Makefile.win install
```

Or skip the build and run the Docker image below.

### Linux

Debian and Ubuntu, after adding the PostgreSQL APT repository (https://wiki.postgresql.org/wiki/Apt):

```bash
sudo apt install postgresql-19 postgresql-19-pgvector
```

Replace `19` with your server version. Or with [[Docker]]:

```bash
docker pull pgvector/pgvector:pg19-trixie
docker run -d --name pg -e POSTGRES_PASSWORD=choose-one -p 5432:5432 pgvector/pgvector:pg19-trixie
```

The image is the official Postgres image with pgvector added (per the pgvector README, checked 2026-12-24).

---

## First commands that prove it works

```sql
-- in psql
SELECT version();
CREATE EXTENSION IF NOT EXISTS vector;
SELECT extversion FROM pg_extension WHERE extname = 'vector';

-- a table for 768-dimension embeddings, the size nomic-embed-text makes
CREATE TABLE docs (id bigserial PRIMARY KEY, body text, embedding vector(768));
CREATE INDEX ON docs USING hnsw (embedding vector_cosine_ops);

-- nearest five by cosine distance, once rows and a query vector exist
-- SELECT body FROM docs ORDER BY embedding <=> '[...]' LIMIT 5;
```

pgvector's distance operators are `<->` (L2), `<#>` (negative inner product), `<=>` (cosine) and `<+>` (L1).

---

## What you can build

- Local document search: embed each paragraph with [[nomic-embed-text]], store it, and find passages by meaning, not by matching words
- The retrieval step of a private RAG chatbot, with [[Ollama]] or [[LM Studio]] answering from the passages found
- One database for an app's ordinary data and its embeddings, so a search can filter by customer, date or category in the same query
- A small business system (contacts, jobs, invoices) with foreign keys that refuse bad data

---

## Line of Ten verdict

We tested it and we recommend it. PostgreSQL is a safe default for any project that needs a real database. pgvector turns it into a capable local vector store with almost no extra setup.

In testing, pgvector with [[nomic-embed-text]] embeddings found the right passages for questions whose words did not appear in the stored text. That is the point of semantic search, and it worked on a laptop with no cloud service.

It suits developers and small teams who are happy to write some SQL. If you want a finished chat-with-documents app instead, take [[AnythingLLM]]. Start with an HNSW index and cosine distance for text embeddings. Match the column size to your embedding model, for example `vector(768)` for nomic-embed-text.

---

## Pairs with

- [[nomic-embed-text]] - a small, open embedding model that runs locally
- [[Ollama]] or [[LM Studio]] - serve the embedding model and the chat model
- [[Docker]] - the quickest way to run Postgres with pgvector on Windows or Linux
- [[smolagents]] - an agent that can query the database as a tool

---

## Closest alternatives

- **SQLite with sqlite-vec** - a single-file database for small, one-person projects. [Repo](https://github.com/asg017/sqlite-vec)
- **Chroma** - an embedding database built for RAG prototypes. [Repo](https://github.com/chroma-core/chroma)
- **Qdrant** - a dedicated vector database server. [Repo](https://github.com/qdrant/qdrant)
- **[[AnythingLLM]]** - a full chat-with-documents app with its own store, no SQL needed

---

## Gotchas

- **Enable the extension in each database.** `CREATE EXTENSION vector;` has to be run once per database, not once per server.
- **Column size must match the model.** A `vector(768)` column only takes 768-number embeddings. If you change embedding model, re-embed everything.
- **HNSW indexes take memory and time to build.** The pgvector README says HNSW has better speed and recall than IVFFlat but builds slower and uses more memory. Raise `maintenance_work_mem` for large builds.
- **pgvector 1.0 changed some defaults.** Iterative index scans are now on by default for HNSW, and IVFFlat's default probes changed. Read the upgrade notes before upgrading an existing database (per the pgvector changelog, checked 2026-12-24).
- **Windows needs a build step** for pgvector unless you use Docker or conda-forge.
- **Set a real password** and keep the server on localhost unless you mean to share it.

---

## Resources

- **Homepage:** https://www.postgresql.org
- **Docs:** https://www.postgresql.org/docs/
- **Licence:** https://www.postgresql.org/about/licence/
- **pgvector:** https://github.com/pgvector/pgvector
- **Postgres.app (macOS):** https://postgresapp.com
- **Repo (mirror):** https://github.com/postgres/postgres
