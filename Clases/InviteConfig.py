import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

class InviteConfig:
    def __init__(self, bot=None, server=None):
        self.bot = bot
        self.server = server
        self.db_path = f"{os.getenv('BOT', 'Oopa')}_bot.db"

    def _get_conn(self):
        """Cria uma conexão limpa e isolada para a thread atual."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def buscar_convite(self, user_id):
        """Retorna o código do convite se o usuário já tiver um."""
        with self._get_conn() as conn:
            cursor = conn.cursor()
            sql = "SELECT invite_code FROM convites WHERE user_id = ?"
            cursor.execute(sql, (str(user_id),))
            result = cursor.fetchone()
            return result['invite_code'] if result else None

    def registrar_convite(self, user_id, code):
        """Salva um novo convite no banco."""
        with self._get_conn() as conn:
            cursor = conn.cursor()
            sql = "INSERT INTO convites (user_id, invite_code, usos_atuais, meta_batida) VALUES (?, ?, 0, 0)"
            cursor.execute(sql, (str(user_id), code))
            conn.commit()

    def adicionar_uso(self, code):
        """Soma +1 ao contador do convite e retorna o total atual."""
        with self._get_conn() as conn:
            cursor = conn.cursor()
            # Atualiza o contador
            sql = "UPDATE convites SET usos_atuais = usos_atuais + 1 WHERE invite_code = ?"
            cursor.execute(sql, (code,))
            conn.commit()
            
            # Busca o novo total atualizado imediatamente de forma limpa
            sql_check = "SELECT user_id, usos_atuais, meta_batida FROM convites WHERE invite_code = ?"
            cursor.execute(sql_check, (code,))
            res = cursor.fetchone()
            return dict(res) if res else None

    def set_meta_batida(self, user_id):
        """Marca que o usuário já recebeu o cargo pela meta."""
        with self._get_conn() as conn:
            cursor = conn.cursor()
            sql = "UPDATE convites SET meta_batida = 1 WHERE user_id = ?"
            cursor.execute(sql, (str(user_id),))
            conn.commit()

    def buscar_dono_do_convite(self, code):
        """Retorna os dados do dono do convite baseado no código."""
        with self._get_conn() as conn:
            cursor = conn.cursor()
            sql = "SELECT user_id, usos_atuais, meta_batida FROM convites WHERE invite_code = ?"
            cursor.execute(sql, (code,))
            res = cursor.fetchone()
            return dict(res) if res else None