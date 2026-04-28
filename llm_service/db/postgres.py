import psycopg2
from psycopg2.extras import RealDictCursor
from llm_service.config.settings import settings
import logging

logger = logging.getLogger(__name__)

class PostgresManager:
    def __init__(self):
        self.conn_params = {
            "user": settings.POSTGRES_USER,
            "password": settings.POSTGRES_PASSWORD,
            "dbname": settings.POSTGRES_DB,
            "host": settings.POSTGRES_HOST,
            "port": settings.POSTGRES_PORT,
            "sslmode": settings.POSTGRES_SSLMODE,
        }

    def get_connection(self):
        try:
            conn = psycopg2.connect(**self.conn_params)
            return conn
        except Exception as e:
            logger.error(f"Error connecting to database: {e}")
            raise

    def execute_query(self, query: str, params: tuple = None):
        conn = self.get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(query, params)
                if cur.description:
                    result = cur.fetchall()
                else:
                    conn.commit()
                    result = [{"status": "success"}]
                return result
        except psycopg2.Error as e:
            conn.rollback()
            error_msg = f"{e}"
            if e.diag.message_hint:
                error_msg += f"\nHINT: {e.diag.message_hint}"
            logger.error(f"Error executing query: {error_msg}")
            raise Exception(error_msg)
        except Exception as e:
            conn.rollback()
            logger.error(f"Error executing query: {e}")
            raise
        finally:
            conn.close()

    def get_schema(self):
        # Helper to get schema for context
        query = """
        SELECT table_name, column_name, data_type
        FROM information_schema.columns
        WHERE table_schema = 'public';
        """
        return self.execute_query(query)
