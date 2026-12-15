# Planted findings: cw-test-python

75 findings were put in this repo on purpose. CodeWatch should report every one of them. Same data for scripts: `expected-findings.json`.

| Type | Planted |
|---|---|
| SAST | 9 |
| SCA | 5 |
| CBOM | 14 |
| AI-BOM | 20 |
| IaC | 16 |
| Secrets | 11 |

## SAST: flaws in the code

| # | CWE | Finding | Location |
|---|---|---|---|
| sast-01 | CWE-89 | SQL injection | `qa-fixtures/sast/app.py:16` |
| sast-02 | CWE-78 | OS command injection | `qa-fixtures/sast/app.py:22` |
| sast-03 | CWE-1336 | Template injection | `qa-fixtures/sast/app.py:27` |
| sast-04 | CWE-502 | Unsafe deserialization (pickle) | `qa-fixtures/sast/app.py:32` |
| sast-05 | CWE-502 | Unsafe deserialization (YAML) | `qa-fixtures/sast/app.py:33` |
| sast-06 | CWE-22 | Path traversal | `qa-fixtures/sast/app.py:38` |
| sast-07 | CWE-601 | Open redirect | `qa-fixtures/sast/app.py:43` |
| sast-08 | CWE-330 | Predictable random token | `qa-fixtures/sast/app.py:53` |
| sast-09 | CWE-489 | Debug mode enabled | `qa-fixtures/sast/app.py:57` |

## SCA: vulnerable dependencies

| # | Package | CVE | Location |
|---|---|---|---|
| sca-01 | PyYAML 5.3 | CVE-2020-1747 | `qa-fixtures/deps/requirements.txt` |
| sca-02 | Jinja2 2.10 | CVE-2019-10906 | `qa-fixtures/deps/requirements.txt` |
| sca-03 | requests 2.19.1 | CVE-2018-18074 | `qa-fixtures/deps/requirements.txt` |
| sca-04 | Django 2.2.0 | CVE-2019-14234 | `qa-fixtures/deps/requirements.txt` |
| sca-05 | urllib3 1.24.1 | CVE-2019-11324 | `qa-fixtures/deps/requirements.txt` |

## CBOM: cryptography in use

| # | Asset | Location |
|---|---|---|
| cbom-01 | AES-256-CBC | `qa-fixtures/crypto/crypto_use.py:14` |
| cbom-02 | 3DES-ECB | `qa-fixtures/crypto/crypto_use.py:18` |
| cbom-03 | 3DES-CBC | `qa-fixtures/crypto/crypto_use.py:19` |
| cbom-04 | MD5 | `qa-fixtures/crypto/crypto_use.py:20` |
| cbom-05 | SHA-1 | `qa-fixtures/crypto/crypto_use.py:21` |
| cbom-06 | RSA-1024 | `qa-fixtures/crypto/crypto_use.py:22` |
| cbom-07 | EC-P-384 | `qa-fixtures/crypto/crypto_use.py:26` |
| cbom-08 | HMAC-SHA-256 | `qa-fixtures/crypto/crypto_use.py:27` |
| cbom-09 | PBKDF2-SHA-256 | `qa-fixtures/crypto/crypto_use.py:28` |
| cbom-10 | RSA-2048 certificate | `qa-fixtures/crypto/certs/server.crt` |
| cbom-11 | RSA-1024 certificate signed with SHA-1 | `qa-fixtures/crypto/certs/weak.crt` |
| cbom-12 | RSA-2048 private key | `qa-fixtures/crypto/certs/server.key` |
| cbom-13 | RSA-1024 private key | `qa-fixtures/crypto/certs/weak.key` |
| cbom-14 | EC-P-256 private key | `qa-fixtures/crypto/certs/ec.key` |

## AI-BOM: AI in use

| # | Kind | Asset | Location |
|---|---|---|---|
| aibom-01 | Model | text-embedding-3-small | `qa-fixtures/ai/ai_use.py:18` |
| aibom-02 | Model | gpt-4o-mini | `qa-fixtures/ai/ai_use.py:19` |
| aibom-03 | Model | claude-sonnet-4-5 | `qa-fixtures/ai/ai_use.py:23` |
| aibom-04 | Model | gpt-4.1 | `qa-fixtures/ai/ai_use.py:27` |
| aibom-05 | Model | llama3.1:8b | `qa-fixtures/ai/ai_use.py:31` |
| aibom-06 | Model | distilbert/distilbert-base-uncased-finetuned-sst-2-english | `qa-fixtures/ai/ai_use.py:35` |
| aibom-07 | Model | tiny-qa.gguf | `qa-fixtures/ai/models/tiny-qa.gguf` |
| aibom-08 | AI service | Anthropic API | `qa-fixtures/ai/ai_use.py:5` |
| aibom-09 | AI service | OpenAI API | `qa-fixtures/ai/ai_use.py:7` |
| aibom-10 | AI service | Ollama | `qa-fixtures/ai/ai_use.py:8` |
| aibom-11 | AI service | Mistral AI API | `qa-fixtures/ai/ai_use.py:43` |
| aibom-12 | Library | anthropic 0.72.0 | `qa-fixtures/ai/ai_use.py:5` |
| aibom-13 | Library | datasets 4.4.1 | `qa-fixtures/ai/ai_use.py:6` |
| aibom-14 | Library | langchain-openai 1.0.2 | `qa-fixtures/ai/ai_use.py:7` |
| aibom-15 | Library | ollama 0.6.0 | `qa-fixtures/ai/ai_use.py:8` |
| aibom-16 | Library | openai 2.7.1 | `qa-fixtures/ai/ai_use.py:9` |
| aibom-17 | Library | transformers 4.57.1 | `qa-fixtures/ai/ai_use.py:10` |
| aibom-18 | MCP server | @modelcontextprotocol/server-github | `qa-fixtures/ai/.mcp.json:3` |
| aibom-19 | MCP server | docs | `qa-fixtures/ai/.mcp.json:8` |
| aibom-20 | Dataset | stanfordnlp/imdb | `qa-fixtures/ai/ai_use.py:39` |

## IaC: misconfigurations

| # | CodeWatch rule | Finding | Location |
|---|---|---|---|
| iac-01 | CW-IAC-AWS-24 | SSH open to the internet | `qa-fixtures/iac/main.tf:2` |
| iac-02 | CW-IAC-AWS-20 | Public S3 bucket | `qa-fixtures/iac/main.tf:12` |
| iac-03 | CW-IAC-AWS-17 | Publicly accessible database | `qa-fixtures/iac/main.tf:21` |
| iac-04 | CW-IAC-AWS-16 | Unencrypted database | `qa-fixtures/iac/main.tf:21` |
| iac-05 | CW-IAC-AWS-3 | Unencrypted volume | `qa-fixtures/iac/main.tf:29` |
| iac-06 | CW-IAC-AWS-62 | IAM policy allows everything | `qa-fixtures/iac/main.tf:35` |
| iac-07 | CW-IAC-K8S-16 | Privileged container | `qa-fixtures/iac/deployment.yaml:2` |
| iac-08 | CW-IAC-K8S-17 | Shares the host PID namespace | `qa-fixtures/iac/deployment.yaml:2` |
| iac-09 | CW-IAC-K8S-19 | Shares the host network | `qa-fixtures/iac/deployment.yaml:2` |
| iac-10 | CW-IAC-K8S-20 | Privilege escalation allowed | `qa-fixtures/iac/deployment.yaml:2` |
| iac-11 | CW-IAC-K8S-23 | Container runs as root | `qa-fixtures/iac/deployment.yaml:2` |
| iac-12 | CW-IAC-K8S-14 | Image uses the latest tag | `qa-fixtures/iac/deployment.yaml:2` |
| iac-13 | CW-IAC-DOCKER-7 | Base image uses the latest tag | `qa-fixtures/iac/Dockerfile:2` |
| iac-14 | CW-IAC-DOCKER-4 | ADD instead of COPY | `qa-fixtures/iac/Dockerfile:3` |
| iac-15 | CW-IAC-DOCKER-1 | SSH port exposed | `qa-fixtures/iac/Dockerfile:4` |
| iac-16 | CW-IAC-DOCKER-3 | Image runs as root | `qa-fixtures/iac/Dockerfile:1` |

## Secrets (all fake)

| # | Finding | Where | Location |
|---|---|---|---|
| secrets-01 | AWS access key ID | Current files | `qa-fixtures/secrets/app.env:2` |
| secrets-02 | AWS secret access key | Current files | `qa-fixtures/secrets/app.env:3` |
| secrets-03 | GitHub token | Current files | `qa-fixtures/secrets/app.env:4` |
| secrets-04 | Stripe key | Current files | `qa-fixtures/secrets/app.env:5` |
| secrets-05 | Slack webhook | Current files | `qa-fixtures/secrets/settings.yaml:2` |
| secrets-06 | Generic API key | Current files | `qa-fixtures/secrets/settings.yaml:3` |
| secrets-07 | Database password in a connection URL | Current files | `qa-fixtures/secrets/settings.yaml:4` |
| secrets-08 | Private key file | Current files | `qa-fixtures/crypto/certs/server.key:1` |
| secrets-09 | Private key file | Current files | `qa-fixtures/crypto/certs/weak.key:1` |
| secrets-10 | Private key file | Current files | `qa-fixtures/crypto/certs/ec.key:1` |
| secrets-11 | GitLab token, deleted but still in Git history | Git history only | `qa-fixtures/secrets/old-deploy.env:1` |

## Must not be reported

Safe code next to the flaws. A finding here is a false positive.

- `qa-fixtures/sast/app.py:48`: Parameterized query (not CWE-89)
- `qa-fixtures/secrets/app.env:6`: Placeholder, not a secret
- `qa-fixtures/ai/ai_use.py:12`: Model name in a comment (not AI)
- `qa-fixtures/ai/ai_use.py:13`: A printer model, not an AI model (not AI)

## What else a scan shows

- One planted file can trigger more than one rule. The IaC files, for example, also trigger best-practice checks that are not listed here.
- A vulnerable package usually has more CVEs than the one listed.
- The rest of the code comes from https://github.com/adeyosemanputra/pygoat and has its own flaws. They are not planted by us and not listed here.
