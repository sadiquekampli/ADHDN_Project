.PHONY: validate run build

# 1. Run Data Quality Validation
validate:
	@echo "Executing DataOps Validation Pipeline..."
	python pipeline.py

# 2. Build the Docker Image
build:
	@echo "Building Docker Image..."
	docker build -t adhdn-detector .

# 3. Run the Docker Container
run:
	@echo "Starting MLOps Inference Container..."
	docker run --rm -v "%cd%/results:/app/results" adhdn-detector