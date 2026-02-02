.PHONY: build run dev

build:
	docker build -t adk-tw-crypto .

run:
	docker run -p 8000:8000 --env-file .env adk-tw-crypto

dev:
	adk web tw_crypto --reload_agents
