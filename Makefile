.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1362 demo
grafico:
	./bin/ara1362 grafico assets/grafico.svg
serve:
	./bin/ara1362 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1362 grafico /tmp/ara1362-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1362-grafico-check.svg
	./bin/ara1362 demo > /dev/null
	./bin/ara1362 archive exemplo/registros.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
