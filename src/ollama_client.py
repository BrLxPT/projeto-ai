import ollama
import json
from typing import Dict, Any, List, Optional
from loguru import logger
import sys
import os

# Adicionar o diretório pai ao path para importar config
sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)
from config.settings import OLLAMA_HOST, DEFAULT_MODEL, MODEL_TEMPERATURE, MAX_TOKENS

class OllamaClient:
    def __init__(self, host: str = OLLAMA_HOST, model: str = DEFAULT_MODEL):
        self.host = host
        self.model = model
        self.client = ollama.Client(host=host)
        self.available_models = []
        self._check_connection()

    def _check_connection(self) -> bool:
        """Verifica se o ollama está a funcionar e lista modelos disponíveis"""
        try:
            self.available_models = [model['name'] for model in self.client.list()['models']]
            logger.info(f"Ligado ao Ollama em {self.host}")
            logger.info(f"Modelos disponíveis: {self.available_models}")

            if self.model not in self.available_models:
                logger.warning(f"Modelo {self.model} não está disponível")