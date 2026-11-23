# Makefile
#
# Provides targets to simplify dev workflow by
# enabling scripts reuse.
# Usage example: In the terminal type the command
# between the quotes: "make run".
# Here "run" is called a target.
#

.PHONY: help
help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'

run: ## Run the app
	@uv run scheduling

run-direct:
	@cd src && python3 -m scheduling

format: format-code format-imports ## Format the code and organize imports

format-code: ## Format the code
	@uv run ruff format .

format-imports: ## Organize imports
	@uvx ruff check --select I --fix .

check: lint check-type ## Check for issues

lint:
	@uvx ruff check .

check-type:
	@uvx ty check .

activate-env:
	. ./.venv/bin/activate

# ------------------------------------------
install-uv:
	curl -LsSf https://astral.sh/uv/install.sh | sh

install-ruff:
	uv add --dev ruff

install-ty:
	uv add --dev ty

install-fastapi:
	uv add "fastapi[standard]"

init:
	uv init
