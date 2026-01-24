.PHONY: venv .venv test clean clean-molecule

venv: .venv

requirements.txt:
	uv pip compile --quiet --output-file requirements.txt --no-header requirements.in

.venv: requirements.txt
	uv venv
	uv pip install -r requirements.txt

venv: .venv

test: .venv
	uv run molecule test -s default
	uv run molecule test -s versioned

clean-molecule: .venv
	uv run molecule destroy -s default
	uv run molecule destroy -s versioned

clean:
	rm -rf .venv
	find . -type d -name '__pycache__' -prune -exec rm -rf {} +
