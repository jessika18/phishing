from feature_extractor import extract_features

url = "https://www.google.com/search?q=test"

features = extract_features(url)

print("Nombre de caractéristiques extraites :", len(features))

for name, value in features.items():
    print(name, "=", value)