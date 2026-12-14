from provider_api import get_airports


def get_all_airports():
    return get_airports(status='all')


def get_active_airports():
    return get_airports(status='active')
