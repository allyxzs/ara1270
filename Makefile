.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1270 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1270 demo
grafico:
	./bin/ara1270 grafico assets/grafico.svg
serve:
	./bin/ara1270 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1270 grafico /tmp/ara1270-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1270-grafico-check.svg
	./bin/ara1270 demo > /dev/null
	./bin/ara1270 funil exemplo/candidatos.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
