import tkinter as tk
import threading
import logging
from app.application import run
from app.core.log import configurar_logger
import time


class TextHandler(logging.Handler):
    def __init__(self, text_widget):
        super().__init__()
        self.text_widget = text_widget

    def emit(self, record):
        msg = self.format(record)

        def append():
            self.text_widget.insert(tk.END, msg + "\n")
            self.text_widget.see(tk.END)

        self.text_widget.after(0, append)

def executar_automacao():
    logger = configurar_logger()
    run()
    time.sleep(5)   # espera 5 segundos
    janela.destroy()  # fecha a janela

def iniciar():
    thread = threading.Thread(target=executar_automacao)
    thread.daemon = True
    thread.start()



# =========================
# Construção da interface
# =========================

janela = tk.Tk()
janela.title("Automação de Notas Fiscais")
janela.geometry("700x400")

text_area = tk.Text(janela, wrap="word")
text_area.pack(expand=True, fill="both")

# Configurar logger para interface
logger = configurar_logger()

text_handler = TextHandler(text_area)
text_handler.setFormatter(logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%H:%M:%S"
))

logging.getLogger().addHandler(text_handler)

# Inicia automaticamente
janela.after(500, iniciar)

janela.mainloop()
