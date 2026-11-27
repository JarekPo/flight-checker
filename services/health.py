from fastapi import HTTPException
from psycopg import OperationalError

from db.connection import get_db_connection


def get_health():
    return {'health': 'ok'}


def get_readiness():
    db_conn = get_db_connection()
    try:
        with db_conn as connection, connection.cursor() as cursor:
            cursor.execute('SELECT 1')
            cursor.fetchone()
    except OperationalError as error:
        raise HTTPException(
            status_code=503,
            detail='Database unavailable',
        ) from error

    return {'status': 'ready'}
