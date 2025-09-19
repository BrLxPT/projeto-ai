import os
from dotenv import load_dotenv

# Carregar variaveis de ambiente
load_dotenv()

# Configurações do Ollama
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "llama3")
MODEL_TEMPERATURE = float(os.getenv("MODEL_TEMPERATURE", "0.7"))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "2000"))

# Configurações de segurança
MAX_FILE_SIZE_MB = int(os.getenv("MAX_FILE_SIZE_MB", "10"))
ALLOWED_FILE_EXTENSIONS = [".txt", ".csv", ".json", ".md", ".py"]
BLOCKED_COMMANDS = ["rm -rf", "del /f", "format", "shutdown"]

# Configurações de sistema
MAX_CURRENT_TASKS = int(os.getenv("MAX_CURRENT_TASKS", "3"))
TIMEOUT_SECONDS = int(os.getenv("TIMEOUT_SECONDS", "30"))

# Configurações de logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = os.getenv("LOG_FILE", "ai_tasks.log")

# Diretórios de trabalho
WORK_DIR = os.getenv("WORK_DIR", os.getcwd())
TEMP_DIR = os.path.join(WORK_DIR, "temp")

# Criar diretório temporário se não existir
os.makedirs(TEMP_DIR, exist_ok=True)