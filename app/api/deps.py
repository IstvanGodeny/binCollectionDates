import json

from app.core.bin_data import fetch_bins_data


def get_bins_data():
    try:
        bins_data = json.load(open('./app/data/bins_collection.json'))
        return bins_data
    except FileNotFoundError:
        bins_data = fetch_bins_data()
        return bins_data

