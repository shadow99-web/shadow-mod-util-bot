"""Tiny health server for Render/Hugging Face style hosts."""
from threading import Thread
from flask import Flask, jsonify

app = Flask(__name__)
@app.get('/')
def index(): return jsonify(status='online', service='shadow-mod-util-bot')
@app.get('/health')
def health(): return jsonify(status='healthy')
def _run(): app.run(host='0.0.0.0', port=7860, use_reloader=False)
def keep_alive(): Thread(target=_run, daemon=True, name='health-server').start()
