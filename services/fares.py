from zoneinfo import ZoneInfo

from db.connection import get_db_connection


async def get_routes():
    query = """
    SELECT DISTINCT from_airport, to_airport
    FROM fares_in_month
    ORDER BY from_airport, to_airport;
    """

    db_conn = get_db_connection()
    with db_conn.cursor() as cursor:
        cursor.execute(query)
        routes = cursor.fetchall()

    return routes or []


async def get_fares(origin: str, destination: str, month: str):
    query = """
    SELECT
        id,
        from_airport,
        to_airport,
        month,
        currency,
        min_fare,
        max_fare,
        avg_fare,
        median_fare,
        inserted_at
    FROM fares_in_month
    WHERE from_airport = %(from_airport)s
        AND to_airport = %(to_airport)s
        AND month = %(month)s
    ORDER BY inserted_at;
    """

    parems = {'from_airport': origin, 'to_airport': destination, 'month': month}

    db_conn = get_db_connection()
    with db_conn.cursor() as cursor:
        cursor.execute(query, params=parems)
        fares = cursor.fetchall()

    for fare in fares:
        fare['inserted_at'] = fare['inserted_at'].astimezone(ZoneInfo('Europe/Dublin')).strftime('%d-%m-%Y %H:%M')

    return {'origin': origin, 'destination': destination, 'month': month, 'fares': fares}
