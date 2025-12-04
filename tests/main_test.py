import unittest
import sys
import os

if __name__ == "__main__":
    # Adiciona a raiz do projeto ao sys.path para encontrar o pacote 'app'
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

    # Descobre automaticamente todos os arquivos de teste que começam com "test_"
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=os.path.dirname(__file__), pattern="test_*.py")

    # Roda todos os testes encontrados
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)
