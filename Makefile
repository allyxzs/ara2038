.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara2038 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2038 demo
grafico:
	./bin/ara2038 grafico assets/grafico.svg
serve:
	./bin/ara2038 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2038 grafico /tmp/ara2038-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2038-grafico-check.svg
	./bin/ara2038 demo > /dev/null
	./bin/ara2038 plan exemplo/items.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
