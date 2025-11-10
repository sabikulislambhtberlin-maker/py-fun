default: run

# Install dependencies from requirements.txt
install:
	pip install -r requirements.txt

# Run the main Python program
run:
	python main.py

# Run all unit tests with pytest
tests:
	pytest -v

# Clean up build artifacts
clean:
	rm -rf build dist *.egg-info __pycache__ */__pycache__

# Package the project into a distributable tarball
package: clean
	python setup.py sdist

# Build everything (install → tests → package)
build: install tests package
	@echo "Build complete!"
