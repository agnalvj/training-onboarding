# Day 1 Notes — 2026-12-15

These notes capture the Mac setup and Docker work completed for the three-day plan. No AWS credentials or DeepSeek API key are recorded here. Keep credentials out of this public repository.

## Mac baseline and installs

Commands:
- python3 --version
- git --version
- docker --version
- aws --version

Initial results:
- Python 3.14.7 and Git 2.39.5 were present.
- Docker and AWS CLI were not found.

Commands:
- docker --version
- docker compose version
- docker run hello-world

Results:
- Docker version 29.10.1, build c48360f.
- Docker Compose version v5.8.1.
- hello-world completed successfully and reported arm64v8.

Command:
- aws --version

Result:
- aws-cli/2.43.7 Python/3.14.10 Darwin/24.6.0 exe/arm64.

Python 3.11:
- The Python.org 3.11.18 source archive was downloaded, but it did not install a python3.11 executable.
- The first virtual-environment attempt failed with: zsh: command not found: python3.11
- Homebrew installed python@3.11 version 3.11.18.
- Verified Python 3.11.18 and created ~/training-onboarding-venv; the activated environment also reported Python 3.11.18.
- The regular python3 command remains Python 3.14.7.

Git identity:
- Git commit name configured as Agnal VJ.
- A private email was configured locally. Public commits were rewritten to use GitHub's noreply address; the private email is intentionally omitted from these public notes.

## Flask and Docker

Commands:
- docker build -t training-app:local .
- docker run --rm -d --name training-app -p 5000:5000 -e TRAINING_DAY=1 training-app:local

The image built successfully from python:3.11-slim. The first container run failed because host port 5000 was already occupied:
- ports are not available: exposing port TCP 0.0.0.0:5000 -> 127.0.0.1:0: listen tcp 0.0.0.0:5000: bind: address already in use

Retry and verification:
- docker run --rm -d --name training-app -p 5001:5000 -e TRAINING_DAY=1 training-app:local
- curl http://localhost:5001/
- curl http://localhost:5001/health
- docker inspect --format '{{.Config.User}}' training-app
- docker stop training-app

Results:
- The container started successfully.
- Home endpoint: Host: 847303fa5f20 | TRAINING_DAY: 1
- Health endpoint: {"status":"ok"}
- Container user: appuser
- Container stopped successfully.

## GitHub

Repository: https://github.com/agnalvj/training-onboarding

- Created a local Git repository and added the Flask app, pinned Flask requirement, Dockerfile, and .gitignore.
- The first commit attempt reported .DS_Store as untracked; .gitignore was added and committed.
- The remote was created as a public repository.
- HTTPS authentication first failed with "Invalid username or token. Password authentication is not supported for Git operations." A token was then used locally; no token is recorded here.
- Push succeeded and main tracks origin/main.
- Baseline commits before this notes update: e0e7295 and e18706c.

## LiteLLM setup

- litellm_config.yaml maps the required client alias local-llama to DeepSeek Flash.
- The config reads DEEPSEEK_API_KEY from the environment. The live model call is pending until a key is supplied privately in the runtime environment.
- No live DeepSeek request has been run from this repository.
- Added the LiteLLM proxy, LangGraph, and OpenAI client packages to requirements.txt; Flask remains pinned at 3.0.3.
- Future local commands (not run here): `export DEEPSEEK_API_KEY='…'`, then `litellm --config litellm_config.yaml --port 4000`; in a second terminal, run `python langgraph_agent.py`.

## Starter files added today

- Added Jenkins stages for checkout, Flask smoke checks, Docker build, ECR push, and ECS service refresh. AWS account ID, ECR repository, ECS cluster, and service must match resources created in FrescoPlay before running this pipeline.
- Added a two-replica Kubernetes Deployment with `/health` probes and a LoadBalancer Service. Replace the example ECR account ID and image tag with the real image before applying.
- Added email, SSN-like, 16-digit-looking number, and selected prompt-injection checks in `guardrails/input_guard.py`; added blocked-word checks in `guardrails/output_guard.py`.
- Added the three-node LangGraph example with a mock order-status result and the `local-llama` LiteLLM alias.
- `git diff --check` completed with no whitespace errors. No Jenkins run, Kubernetes apply, live LiteLLM request, AWS/ECR action, or FrescoPlay run was performed on the Mac.

## Still pending

- Replace ACCOUNT_ID in k8s/deployment.yaml and AWS_ACCOUNT_ID in Jenkinsfile after ECR is created in FrescoPlay.
- Run the LiteLLM and LangGraph exercises after setting DEEPSEEK_API_KEY locally.
- Clone or pull the latest repository in FrescoPlay and complete the ECR workflow.
- Capture the task-sheet screenshots for the repository deliverable and FrescoPlay results; screenshots were not provided for this notes file.
