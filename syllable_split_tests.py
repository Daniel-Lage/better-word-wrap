import unittest
from syllable_split import syllable_split


class TestSyllableSplit(unittest.TestCase):
    CATEGORY_TESTS = {
        "vogais idênticas": [
            ("cafeeira", ["ca", "fe", "ei", "ra"]),
            ("friíssimo", ["fri", "ís", "si", "mo"]),
            ("álcool", ["ál", "co", "ol"]),
            ("cooperante", ["co", "o", "pe", "ran", "te"]),
            ("empreendedor", ["em", "pre", "en", "de", "dor"]),
            ("voo", ["vo", "o"]),
        ],
        "hiatos": [
            ("dia", ["di", "a"]),
            ("saúde", ["sa", "ú", "de"]),
            ("ruim", ["ru", "im"]),
            ("voar", ["vo", "ar"]),
            ("fiel", ["fi", "el"]),
            ("ruína", ["ru", "í", "na"]),
        ],
        "dígrafos rr, ss, sc": [
            ("terra", ["ter", "ra"]),
            ("vassoura", ["vas", "sou", "ra"]),
            ("assinalar", ["as", "si", "na", "lar"]),
            ("descida", ["des", "ci", "da"]),
            ("desça", ["des", "ça"]),
            ("exceder", ["ex", "ce", "der"]),
        ],
        "ditongos": [
            ("ideia", ["i", "dei", "a"]),
            ("chapéu", ["cha", "péu"]),
            ("praia", ["prai", "a"]),
            ("noite", ["noi", "te"]),
            ("animais", ["a", "ni", "mais"]),
            ("papagaio", ["pa", "pa", "gai", "o"]),
        ],
        "tritongos": [
            ("Uruguai", ["U", "ru", "guai"]),
            ("averiguei", ["a", "ve", "ri", "guei"]),
            ("enxaguei", ["en", "xa", "guei"]),
            ("saguão", ["sa", "guão"]),
            ("iguais", ["i", "guais"]),
            ("quão", ["quão"]),
        ],
        "encontros consonantais perfeitos": [
            ("blusa", ["blu", "sa"]),
            ("preto", ["pre", "to"]),
            ("atlântico", ["a", "tlân", "ti", "co"]),
            ("livraria", ["li", "vra", "ri", "a"]),
            ("biblioteca", ["bi", "bli", "o", "te", "ca"]),
            ("bruta", ["bru", "ta"]),
        ],
        "dígrafos ch, lh, nh, qu, gu": [
            ("chave", ["cha", "ve"]),
            ("folhear", ["fo", "lhe", "ar"]),
            ("arranhar", ["ar", "ra", "nhar"]),
            ("queijo", ["quei", "jo"]),
            ("quilo", ["qui", "lo"]),
            ("gueixa", ["guei", "xa"]),
        ],
    }

    def assertSyllables(self, word, expected):
        actual = list(syllable_split(word))
        self.assertEqual(
            actual,
            expected,
            msg=f"{word}: expected {expected}, got {actual}",
        )

    def run_category(self, category_name):
        tests = self.CATEGORY_TESTS.get(category_name, [])
        self.assertTrue(
            tests,
            msg=f"No tests defined for category '{category_name}'",
        )
        for word, syllables in tests:
            with self.subTest(word=word, category=category_name):
                self.assertSyllables(word, syllables)

    def test_vogais_identicas(self):
        self.run_category("vogais idênticas")

    def test_hiatos(self):
        self.run_category("hiatos")

    def test_digrafos_rr_ss_sc(self):
        self.run_category("dígrafos rr, ss, sc")

    def test_ditongos(self):
        self.run_category("ditongos")

    def test_tritongos(self):
        self.run_category("tritongos")

    def test_encontros_consonantais_perfeitos(self):
        self.run_category("encontros consonantais perfeitos")

    def test_digrafos_ch_lh_nh_qu_gu(self):
        self.run_category("dígrafos ch, lh, nh, qu, gu")


if __name__ == "__main__":
    unittest.main()
