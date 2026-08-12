# Contract d'interface — Features attendues

Ce document liste les colonnes (features) utilisées par l'interface et leurs types attendus.

Remarque: l'ordre exact des colonnes doit être respecté lors de la préparation du DataFrame passé au modèle.

## Types
- `int{-1,0,1}` : valeurs catégorielles codées en -1/0/1 (ex: présence / suspicion / absence)
- `float` : valeurs numériques (compteurs, longueurs, durées, etc.)

## Features (ordre)

```text
qty_dot_url: float
qty_hyphen_url: float
qty_underline_url: float
qty_slash_url: float
qty_questionmark_url: float
qty_equal_url: float
qty_at_url: float
qty_and_url: float
qty_exclamation_url: float
qty_space_url: float
qty_tilde_url: float
qty_comma_url: float
qty_plus_url: float
qty_asterisk_url: float
qty_hashtag_url: float
qty_dollar_url: float
qty_percent_url: float
qty_tld_url: float
length_url: float
qty_dot_domain: float
qty_hyphen_domain: float
qty_underline_domain: float
qty_slash_domain: float
qty_questionmark_domain: float
qty_equal_domain: float
qty_at_domain: float
qty_and_domain: float
qty_exclamation_domain: float
qty_space_domain: float
qty_tilde_domain: float
qty_comma_domain: float
qty_plus_domain: float
qty_asterisk_domain: float
qty_hashtag_domain: float
qty_dollar_domain: float
qty_percent_domain: float
qty_vowels_domain: float
domain_length: float
domain_in_ip: int{-1,0,1}
server_client_domain: int{-1,0,1}
qty_dot_directory: float
qty_hyphen_directory: float
qty_underline_directory: float
qty_slash_directory: float
qty_questionmark_directory: float
qty_equal_directory: float
qty_at_directory: float
qty_and_directory: float
qty_exclamation_directory: float
qty_space_directory: float
qty_tilde_directory: float
qty_comma_directory: float
qty_plus_directory: float
qty_asterisk_directory: float
qty_hashtag_directory: float
qty_dollar_directory: float
qty_percent_directory: float
directory_length: float
qty_dot_file: float
qty_hyphen_file: float
qty_underline_file: float
qty_slash_file: float
qty_questionmark_file: float
qty_equal_file: float
qty_at_file: float
qty_and_file: float
qty_exclamation_file: float
qty_space_file: float
qty_tilde_file: float
qty_comma_file: float
qty_plus_file: float
qty_asterisk_file: float
qty_hashtag_file: float
qty_dollar_file: float
qty_percent_file: float
file_length: float
qty_dot_params: float
qty_hyphen_params: float
qty_underline_params: float
qty_slash_params: float
qty_questionmark_params: float
qty_equal_params: float
qty_at_params: float
qty_and_params: float
qty_exclamation_params: float
qty_space_params: float
qty_tilde_params: float
qty_comma_params: float
qty_plus_params: float
qty_asterisk_params: float
qty_hashtag_params: float
qty_dollar_params: float
qty_percent_params: float
params_length: float
tld_present_params: int{-1,0,1}
qty_params: float
email_in_url: int{-1,0,1}
time_response: float
domain_spf: int{-1,0,1}
asn_ip: float
time_domain_activation: float
time_domain_expiration: float
qty_ip_resolved: float
qty_nameservers: float
qty_mx_servers: float
ttl_hostname: float
tls_ssl_certificate: int{-1,0,1}
qty_redirects: float
url_google_index: int{-1,0,1}
domain_google_index: int{-1,0,1}
url_shortened: int{-1,0,1}
```

## Contrat d'usage
- Le modèle `model.pkl` doit accepter un `pandas.DataFrame` avec exactement ces colonnes dans cet ordre.
- Le format recommandé pour le modèle est un objet entraîné scikit-learn sérialisé avec `joblib.dump(model, 'model.pkl')`.
- Si certains champs sont manquants côté modèle, renvoyer une erreur claire et indiquer les colonnes manquantes.
