import json
import requests
import pandas as pd
import csv


def parse():
    with open('temp/sample.csv', 'r') as f_csv:
        headers_str = f_csv.readlines()[0]

    headers = headers_str.split(',')
    with open('output.csv', 'w') as writer:

        with open('temp/parcel_zip.json', 'r') as f_json:
            data = json.load(f_json)
        for feature in data['features']:
            attr = feature["attributes"]
            if attr.get('MAIL_ZIP') == "85201":
                print(f"\n{attr.get('OBJECTID')}")
                for header in headers:
                    print(f'{header}:{attr.get(header)}')


def get_all():
    all_features = []
    offset = 0

    # apn = 10111138
    # 85201
    while True:
        params = {
            "where": "MAIL_ZIP LIKE '85201%'",
            # "where": "APN LIKE '10111138%'",
            "outFields": "*",
            "f": "geojson",
            "resultOffset": offset,
            "resultRecordCount": 2000
        }
        url = 'https://services.arcgis.com/ykpntM6e3tHvzKRJ/arcgis/rest/services/Parcels_view/FeatureServer/0/query'
        r = requests.get(url, params=params).json()
        feats = r.get("features", [])
        if not feats:
            break
        all_features.extend(feats)
        offset += 2000
    # df = pd.json_normalize(all_features)

    with open('temp/sample.csv', 'r') as f_csv:
        headers_str = f_csv.readlines()[0]


    headers = headers_str.split(',')

    with open('output2.csv', 'w', newline='') as csvfile:
        # writer.write(','.join(headers))
        # for feature in all_features:
        #     d = ''
        #     attr = feature["properties"]
        #     for header in headers:
        #         if header in attr.keys():
        #             if attr.get(header):
        #                 d += str(attr.get(header)) + ','
        #             else:
        #                 d += '' + ','
        #     writer.write(d[:-1] + '\n')
        head = all_features[0]["properties"].keys()
        csv_writer = csv.writer(csvfile)
        csv_writer.writerow(head)
        for feature in all_features:
            d = []
            attr = feature["properties"]
            for v in attr.values():
                if v:
                    d.append(v)
                else:
                    d.append('')
            csv_writer.writerow(d)


get_all()

