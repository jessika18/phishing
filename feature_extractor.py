from urllib.parse import urlparse, parse_qs
import re


SPECIAL_CHARS = [
    ".",
    "-",
    "_",
    "/",
    "?",
    "=",
    "@",
    "&",
    "!",
    " ",
    "~",
    ",",
    "+",
    "*",
    "#",
    "$",
    "%"
]


def count_chars(text, char):
    """Compte le nombre d'occurrences d'un caractère."""
    return text.count(char)


def extract_features(url):
    """
    Extrait les caractéristiques URL utilisées
    par le dataset PhiUSIIL.
    """

    # Ajouter un schéma si l'utilisateur ne l'a pas fourni
    if not url.startswith(("http://", "https://")):
        url = "http://" + url

    parsed = urlparse(url)

    domain = parsed.netloc.lower()
    path = parsed.path
    query = parsed.query

    # Enlever éventuellement le port
    domain = domain.split(":")[0]

    # Partie directory
    directory = path.rsplit("/", 1)[0] if "/" in path else ""

    # Partie fichier
    file_part = path.rsplit("/", 1)[-1] if path else ""

    # Paramètres
    params = query

    features = {}

    # =====================================================
    # URL
    # =====================================================

    for char, name in zip(
        SPECIAL_CHARS,
        [
            "dot",
            "hyphen",
            "underline",
            "slash",
            "questionmark",
            "equal",
            "at",
            "and",
            "exclamation",
            "space",
            "tilde",
            "comma",
            "plus",
            "asterisk",
            "hashtag",
            "dollar",
            "percent",
        ],
    ):
        features[f"qty_{name}_url"] = count_chars(url, char)

    # TLD
    tld = domain.split(".")[-1] if "." in domain else ""
    features["qty_tld_url"] = len(tld)

    features["length_url"] = len(url)

    # =====================================================
    # DOMAIN
    # =====================================================

    for char, name in zip(
        SPECIAL_CHARS,
        [
            "dot",
            "hyphen",
            "underline",
            "slash",
            "questionmark",
            "equal",
            "at",
            "and",
            "exclamation",
            "space",
            "tilde",
            "comma",
            "plus",
            "asterisk",
            "hashtag",
            "dollar",
            "percent",
        ],
    ):
        features[f"qty_{name}_domain"] = count_chars(domain, char)

    features["qty_vowels_domain"] = sum(
        1 for c in domain.lower() if c in "aeiou"
    )

    features["domain_length"] = len(domain)

    # Domain sous forme d'adresse IP
    features["domain_in_ip"] = int(
        bool(re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", domain))
    )

    # Présence de "client" / "server" dans le domaine
    features["server_client_domain"] = int(
        "server" in domain.lower() or "client" in domain.lower()
    )

    # =====================================================
    # DIRECTORY
    # =====================================================

    for char, name in zip(
        SPECIAL_CHARS,
        [
            "dot",
            "hyphen",
            "underline",
            "slash",
            "questionmark",
            "equal",
            "at",
            "and",
            "exclamation",
            "space",
            "tilde",
            "comma",
            "plus",
            "asterisk",
            "hashtag",
            "dollar",
            "percent",
        ],
    ):
        features[f"qty_{name}_directory"] = count_chars(directory, char)

    features["directory_length"] = len(directory)

    # =====================================================
    # FILE
    # =====================================================

    for char, name in zip(
        SPECIAL_CHARS,
        [
            "dot",
            "hyphen",
            "underline",
            "slash",
            "questionmark",
            "equal",
            "at",
            "and",
            "exclamation",
            "space",
            "tilde",
            "comma",
            "plus",
            "asterisk",
            "hashtag",
            "dollar",
            "percent",
        ],
    ):
        features[f"qty_{name}_file"] = count_chars(file_part, char)

    features["file_length"] = len(file_part)

    # =====================================================
    # PARAMS
    # =====================================================

    for char, name in zip(
        SPECIAL_CHARS,
        [
            "dot",
            "hyphen",
            "underline",
            "slash",
            "questionmark",
            "equal",
            "at",
            "and",
            "exclamation",
            "space",
            "tilde",
            "comma",
            "plus",
            "asterisk",
            "hashtag",
            "dollar",
            "percent",
        ],
    ):
        features[f"qty_{name}_params"] = count_chars(params, char)

    features["params_length"] = len(params)

    features["tld_present_params"] = int(
        bool(tld and tld.lower() in params.lower())
    )

    parsed_params = parse_qs(query)
    features["qty_params"] = len(parsed_params)

    # Email dans l'URL
    features["email_in_url"] = int(
        bool(
            re.search(
                r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
                url,
            )
        )
    )

    return features