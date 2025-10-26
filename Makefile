.PHONY: venv test converge verify clean

venv:
	uv venv --seed .venv
	uv pip install -r requirements-dev.txt

lint:
	.venv/bin/ansible-lint

test:
	.venv/bin/molecule test

converge:
	.venv/bin/molecule converge

verify:
	.venv/bin/molecule verify

clean:
	.venv/bin/molecule destroy
