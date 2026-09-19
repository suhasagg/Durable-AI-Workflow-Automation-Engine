up:
	docker compose up --build
down:
	docker compose down -v
python-test:
	cd python-engine && pytest -q
java-test:
	cd java-actions && mvn test
