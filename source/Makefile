.PHONY: test doctor listen
test:
	python3 test.py
doctor:
	./netke doctor
	python3 studio/setup_voice.py --check
listen:
	env/voice/bin/python studio/qc.py projects/B11/film/final.mp4 projects/royal/film/final.mp4 projects/B6/film/preview.mp4
