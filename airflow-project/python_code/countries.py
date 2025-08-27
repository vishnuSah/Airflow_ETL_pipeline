import requests
import pandas as pd 

def get_countries_data():

    try:
        countries = ['Republic of India', 'Australia', 'Russia', 'China', 'Japan', 'Germany', 'South Korea','UAE','France']
        df_list = []

        parameter = {
            'fields':'name,capital,languages,currencies,population,continents'
        }

        for country in countries:
            try:
                response = requests.get(f"https://restcountries.com/v3.1/name/{country}/", params=parameter)
                print("Data fetched for::",country)
            except Exception as ex:
                print("Exception Occurred in API Call::", ex)

            country_names = response.json()

            if 'Republic of China' in str(country_names):
                name = country_names[3]
            else:
                name = country_names[0]

            data = {
            'name': name['name']['official'],
            'known_as' : name['name']['common'],
            'currency' : ','.join(list(name['currencies'])),
            'capital' : ','.join(name['capital']),
            'languages' : ','.join([v for k,v in name['languages'].items()]),
            'population' : name['population'],
            'continents' :','.join(name['continents'])
            }

            df_list.append(data)

        return df_list
    except Exception as ex:
        print("Exception Occurred in countries func::", ex)


def extract_data():
    try:
        df_list = get_countries_data()
        # print(df_list)
        df = pd.DataFrame(df_list)
        return df

    except Exception as ex:
        print("Exception Occurred in main::",ex)

if __name__ == '__main__':
    extract_data()