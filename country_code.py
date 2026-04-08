country_code = {'Canada':'0091',
                'Australia':'0025',
                'United States':'0977'}

print("Country code for Canada - ")
print(country_code.get('Canada', 'Not Found'))

print("Country code for Australia - ")
print(country_code.get('Australia', 'Not Found'))

print("Country code for United States - ")
print(country_code.get('United States', 'Not Found'))

print("Country code for Germany - ")
print(country_code.get('Germany', 'Not Found'))