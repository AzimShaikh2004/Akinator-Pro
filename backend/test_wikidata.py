import urllib.request
import urllib.parse
import json

url = 'https://query.wikidata.org/sparql'
query = """
SELECT ?itemLabel ?genderLabel ?countryLabel ?occupationLabel WHERE {
  ?item wdt:P31 wd:Q5; 
        wikibase:sitelinks ?sitelinks .
  FILTER(?sitelinks > 150)
  OPTIONAL { ?item wdt:P21 ?gender . }
  OPTIONAL { ?item wdt:P27 ?country . }
  OPTIONAL { ?item wdt:P106 ?occupation . }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
LIMIT 20
"""

req = urllib.request.Request(
    url + '?query=' + urllib.parse.quote(query), 
    headers={'Accept': 'application/sparql-results+json', 'User-Agent': 'AkinatorBot/1.0'}
)

res = urllib.request.urlopen(req)
data = json.loads(res.read())
for row in data['results']['bindings']:
    print(row.get('itemLabel', {}).get('value'), "-", row.get('occupationLabel', {}).get('value'))
