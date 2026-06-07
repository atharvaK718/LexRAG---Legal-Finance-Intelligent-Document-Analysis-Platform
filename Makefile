.PHONY: help setup install dev-backend dev-frontend worker test test-unit test-integration test-adversarial lint format eval docker-up docker-down migrate seed benchmark finetune clean

help: ## Show this help message
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)

setup: ## Initial project setup
	cd backend && poetry install
	cd backend && cp -n .env.example .env || true
	@echo "Backend setup complete. Please update backend/.env with your credentials."
	cd frontend && npm install
	@echo "Frontend setup complete."

install: ## Install all dependencies (Frontend & Backend)
	@echo "Installing frontend dependencies..."
	cd frontend && npm install
	@echo "Installing backend dependencies..."
	cd backend && poetry install

dev-backend: ## Run the FastAPI backend locally
	cd backend && poetry run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

dev-frontend: ## Run the Next.js frontend locally
	cd frontend && npm run dev

worker: ## Run the backend Celery worker
	cd backend && poetry run celery -A ingestion.workers.celery_app worker --loglevel=info

test: ## Run backend unit tests
	cd backend && poetry run pytest tests/

test-unit: ## Run backend unit tests only
	cd backend && poetry run pytest tests/unit/

test-integration: ## Run backend integration tests
	cd backend && poetry run pytest tests/integration/

test-adversarial: ## Run backend adversarial tests
	cd backend && poetry run pytest tests/adversarial/

lint: ## Run linting across the monorepo
	@echo "Linting frontend..."
	cd frontend && npm run lint
	@echo "Linting backend..."
	cd backend && poetry run ruff check .
	cd backend && poetry run mypy .

format: ## Format backend code
	cd backend && poetry run black .
	cd backend && poetry run isort .

eval: ## Run the AI evaluation pipeline
	@echo "Running evaluation framework..."
	cd backend && poetry run python -m evaluation.evaluator

docker-up: ## Spin up the entire infrastructure via Docker Compose
	docker-compose up -d

docker-down: ## Tear down the Docker Compose infrastructure
	docker-compose down

migrate: ## Run database migrations
	cd backend && poetry run alembic upgrade head

seed: ## Seed the database with initial data
	cd backend && poetry run python scripts/seed_data.py

benchmark: ## Run retrieval benchmarks
	cd backend && poetry run python scripts/benchmark_retrieval.py

finetune: ## Run embedding finetuning script
	cd backend && poetry run python scripts/finetune_embeddings.py

clean: ## Clean up caches and coverage files
	cd backend && find . -type d -name "__pycache__" -exec rm -rf {} +
	cd backend && find . -type d -name ".pytest_cache" -exec rm -rf {} +
	cd backend && find . -type d -name ".mypy_cache" -exec rm -rf {} +
	cd backend && find . -type d -name ".ruff_cache" -exec rm -rf {} +
	cd backend && rm -rf .coverage htmlcov
